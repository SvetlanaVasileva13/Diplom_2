import requests
import allure
from data import ORDERS_ENDPOINT, INGREDIENTS_ENDPOINT, MESSAGE_INGREDIENTS_REQUIRED, MESSAGE_UNAUTHORIZED, BASE_URL


class TestOrders:
    
    @allure.title("Создание заказа с авторизацией")
    @allure.description("Проверка успешного создания заказа авторизованным пользователем")
    def test_create_order_with_auth(self, create_test_user):
        # Получаем список ингредиентов
        ingredients_response = requests.get(f"{BASE_URL}{INGREDIENTS_ENDPOINT}")
        ingredients = ingredients_response.json()["data"]
        
        # Берём первые два ингредиента
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        
        # Создаём заказ с авторизацией
        headers = {"Authorization": create_test_user["access_token"]}
        order_data = {"ingredients": ingredient_hashes}
        
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=order_data, headers=headers)
        
        assert response.status_code == 200
        assert response.json()["success"] == True
        assert "order" in response.json()
        assert "number" in response.json()["order"]
    
    @allure.title("Создание заказа без авторизации")
    @allure.description("Проверка ошибки при создании заказа неавторизованным пользователем")
    def test_create_order_without_auth(self):
        # Получаем список ингредиентов
        ingredients_response = requests.get(f"{BASE_URL}{INGREDIENTS_ENDPOINT}")
        ingredients = ingredients_response.json()["data"]
        
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        
        order_data = {"ingredients": ingredient_hashes}
        
        # Создаём заказ без авторизации
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=order_data)
        
        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == MESSAGE_UNAUTHORIZED
    
    @allure.title("Создание заказа с ингредиентами")
    @allure.description("Проверка успешного создания заказа с валидными ингредиентами")
    def test_create_order_with_ingredients(self, create_test_user):
        ingredients_response = requests.get(f"{BASE_URL}{INGREDIENTS_ENDPOINT}")
        ingredients = ingredients_response.json()["data"]
        
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        
        headers = {"Authorization": create_test_user["access_token"]}
        order_data = {"ingredients": ingredient_hashes}
        
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=order_data, headers=headers)
        
        assert response.status_code == 200
        assert response.json()["success"] == True
        assert response.json()["order"]["number"] > 0
    
    @allure.title("Создание заказа без ингредиентов")
    @allure.description("Проверка ошибки при создании заказа без ингредиентов")
    def test_create_order_without_ingredients(self, create_test_user):
        headers = {"Authorization": create_test_user["access_token"]}
        order_data = {"ingredients": []}
        
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=order_data, headers=headers)
        
        assert response.status_code == 400
        assert response.json()["success"] == False
        assert response.json()["message"] == MESSAGE_INGREDIENTS_REQUIRED
    
    @allure.title("Создание заказа с неверным хешем ингредиента")
    @allure.description("Проверка ошибки при создании заказа с невалидным хешем")
    def test_create_order_with_invalid_ingredient_hash(self, create_test_user):
        headers = {"Authorization": create_test_user["access_token"]}
        order_data = {"ingredients": ["invalid_hash_12345"]}
        
        response = requests.post(f"{BASE_URL}{ORDERS_ENDPOINT}", json=order_data, headers=headers)
        
        assert response.status_code == 500
        