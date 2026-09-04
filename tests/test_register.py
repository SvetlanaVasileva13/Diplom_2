import allure
from data import MESSAGE_USER_EXISTS, MESSAGE_REQUIRED_FIELDS


class TestRegister:
    
    @allure.title("Создание уникального пользователя - статус 200")
    def test_create_unique_user_status_code(self, api_client, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123",
            "name": "TestUser"
        }
        response = api_client.register_user(user_data)
        assert response.status_code == 200
    
    @allure.title("Создание уникального пользователя - success")
    def test_create_unique_user_success(self, api_client, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123",
            "name": "TestUser"
        }
        response = api_client.register_user(user_data)
        assert response.json()["success"] == True
    
    @allure.title("Создание уникального пользователя - accessToken")
    def test_create_unique_user_access_token(self, api_client, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123",
            "name": "TestUser"
        }
        response = api_client.register_user(user_data)
        assert "accessToken" in response.json()
    
    @allure.title("Создание уникального пользователя - refreshToken")
    def test_create_unique_user_refresh_token(self, api_client, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123",
            "name": "TestUser"
        }
        response = api_client.register_user(user_data)
        assert "refreshToken" in response.json()
    
    @allure.title("Создание уникального пользователя - email")
    def test_create_unique_user_email(self, api_client, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123",
            "name": "TestUser"
        }
        response = api_client.register_user(user_data)
        assert response.json()["user"]["email"] == user_data["email"]
    
    @allure.title("Создание уникального пользователя - name")
    def test_create_unique_user_name(self, api_client, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123",
            "name": "TestUser"
        }
        response = api_client.register_user(user_data)
        assert response.json()["user"]["name"] == user_data["name"]
    
    @allure.title("Создание уже зарегистрированного пользователя - статус 403")
    def test_create_duplicate_user_status_code(self, api_client, register_existing_user):
        response = api_client.register_user(register_existing_user)
        assert response.status_code == 403
    
    @allure.title("Создание уже зарегистрированного пользователя - success false")
    def test_create_duplicate_user_success(self, api_client, register_existing_user):
        response = api_client.register_user(register_existing_user)
        assert response.json()["success"] == False
    
    @allure.title("Создание уже зарегистрированного пользователя - message")
    def test_create_duplicate_user_message(self, api_client, register_existing_user):
        response = api_client.register_user(register_existing_user)
        assert response.json()["message"] == MESSAGE_USER_EXISTS
    
    @allure.title("Создание пользователя без обязательного поля - статус 403")
    def test_create_user_without_required_field_status_code(self, api_client, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123"
        }
        response = api_client.register_user(user_data)
        assert response.status_code == 403
    
    @allure.title("Создание пользователя без обязательного поля - success false")
    def test_create_user_without_required_field_success(self, api_client, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123"
        }
        response = api_client.register_user(user_data)
        assert response.json()["success"] == False
    
    @allure.title("Создание пользователя без обязательного поля - message")
    def test_create_user_without_required_field_message(self, api_client, generate_unique_email):
        user_data = {
            "email": generate_unique_email(),
            "password": "password123"
        }
        response = api_client.register_user(user_data)
        assert response.json()["message"] == MESSAGE_REQUIRED_FIELDS
        