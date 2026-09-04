import allure
from data import MESSAGE_INGREDIENTS_REQUIRED


class TestOrders:
    
    @allure.title("Создание заказа с авторизацией - статус 200")
    def test_create_order_with_auth_status_code(self, api_client, create_test_user):
        ingredients = api_client.get_ingredients().json()["data"]
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        order_data = {"ingredients": ingredient_hashes}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert response.status_code == 200
    
    @allure.title("Создание заказа с авторизацией - success")
    def test_create_order_with_auth_success(self, api_client, create_test_user):
        ingredients = api_client.get_ingredients().json()["data"]
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        order_data = {"ingredients": ingredient_hashes}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert response.json()["success"] == True
    
    @allure.title("Создание заказа с авторизацией - order в ответе")
    def test_create_order_with_auth_order(self, api_client, create_test_user):
        ingredients = api_client.get_ingredients().json()["data"]
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        order_data = {"ingredients": ingredient_hashes}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert "order" in response.json()
    
    @allure.title("Создание заказа с авторизацией - number в ответе")
    def test_create_order_with_auth_number(self, api_client, create_test_user):
        ingredients = api_client.get_ingredients().json()["data"]
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        order_data = {"ingredients": ingredient_hashes}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert "number" in response.json()["order"]
    
    @allure.title("Создание заказа без авторизации - статус 200")
    def test_create_order_without_auth_status_code(self, api_client):
        ingredients = api_client.get_ingredients().json()["data"]
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        order_data = {"ingredients": ingredient_hashes}
        
        response = api_client.create_order(order_data)
        assert response.status_code == 200
    
    @allure.title("Создание заказа без авторизации - success")
    def test_create_order_without_auth_success(self, api_client):
        ingredients = api_client.get_ingredients().json()["data"]
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        order_data = {"ingredients": ingredient_hashes}
        
        response = api_client.create_order(order_data)
        assert response.json()["success"] == True
    
    @allure.title("Создание заказа с ингредиентами - статус 200")
    def test_create_order_with_ingredients_status_code(self, api_client, create_test_user):
        ingredients = api_client.get_ingredients().json()["data"]
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        order_data = {"ingredients": ingredient_hashes}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert response.status_code == 200
    
    @allure.title("Создание заказа с ингредиентами - number > 0")
    def test_create_order_with_ingredients_number(self, api_client, create_test_user):
        ingredients = api_client.get_ingredients().json()["data"]
        ingredient_hashes = [ingredients[0]["_id"], ingredients[1]["_id"]]
        order_data = {"ingredients": ingredient_hashes}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert response.json()["order"]["number"] > 0
    
    @allure.title("Создание заказа без ингредиентов - статус 400")
    def test_create_order_without_ingredients_status_code(self, api_client, create_test_user):
        order_data = {"ingredients": []}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert response.status_code == 400
    
    @allure.title("Создание заказа без ингредиентов - success false")
    def test_create_order_without_ingredients_success(self, api_client, create_test_user):
        order_data = {"ingredients": []}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert response.json()["success"] == False
    
    @allure.title("Создание заказа без ингредиентов - message")
    def test_create_order_without_ingredients_message(self, api_client, create_test_user):
        order_data = {"ingredients": []}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert response.json()["message"] == MESSAGE_INGREDIENTS_REQUIRED
    
    @allure.title("Создание заказа с неверным хешем - статус 500")
    def test_create_order_with_invalid_hash_status_code(self, api_client, create_test_user):
        order_data = {"ingredients": ["invalid_hash_12345"]}
        access_token = create_test_user["access_token"]
        
        response = api_client.create_order(order_data, access_token)
        assert response.status_code == 500
        