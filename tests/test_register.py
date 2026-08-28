import requests
import allure
from data import MESSAGE_USER_EXISTS, MESSAGE_REQUIRED_FIELDS


class TestRegister:
    
    @allure.title("Создание уникального пользователя")
    @allure.description("Проверка успешной регистрации нового уникального пользователя")
    def test_create_unique_user(self, register_url, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123",
            "name": "TestUser"
        }
        
        response = requests.post(register_url, json=user_data)
        
        assert response.status_code == 200
        assert response.json()["success"] == True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()
        assert response.json()["user"]["email"] == user_data["email"]
        assert response.json()["user"]["name"] == user_data["name"]
    
    @allure.title("Создание уже зарегистрированного пользователя")
    @allure.description("Проверка ошибки при регистрации существующего пользователя")
    def test_create_duplicate_user(self, register_url, register_existing_user):
        # Пытаемся создать того же пользователя ещё раз
        response = requests.post(register_url, json=register_existing_user)
        
        assert response.status_code == 403
        assert response.json()["success"] == False
        assert response.json()["message"] == MESSAGE_USER_EXISTS
    
    @allure.title("Создание пользователя без обязательного поля")
    @allure.description("Проверка ошибки при регистрации без одного из обязательных полей")
    def test_create_user_without_required_field(self, register_url, generate_unique_email):
        # Без поля name
        user_data = {
            "email": generate_unique_email(),
            "password": "password123"
        }
        
        response = requests.post(register_url, json=user_data)
        
        assert response.status_code == 403
        assert response.json()["success"] == False
        assert response.json()["message"] == MESSAGE_REQUIRED_FIELDS
        