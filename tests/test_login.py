import allure
from data import MESSAGE_INCORRECT_CREDENTIALS


class TestLogin:
    
    @allure.title("Вход под существующим пользователем - статус 200")
    def test_login_existing_user_status_code(self, api_client, create_test_user):
        user_data = create_test_user["user_data"]
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        response = api_client.login_user(login_data)
        assert response.status_code == 200
    
    @allure.title("Вход под существующим пользователем - success")
    def test_login_existing_user_success(self, api_client, create_test_user):
        user_data = create_test_user["user_data"]
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        response = api_client.login_user(login_data)
        assert response.json()["success"] == True
    
    @allure.title("Вход под существующим пользователем - accessToken")
    def test_login_existing_user_access_token(self, api_client, create_test_user):
        user_data = create_test_user["user_data"]
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        response = api_client.login_user(login_data)
        assert "accessToken" in response.json()
    
    @allure.title("Вход под существующим пользователем - refreshToken")
    def test_login_existing_user_refresh_token(self, api_client, create_test_user):
        user_data = create_test_user["user_data"]
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        response = api_client.login_user(login_data)
        assert "refreshToken" in response.json()
    
    @allure.title("Вход под существующим пользователем - email")
    def test_login_existing_user_email(self, api_client, create_test_user):
        user_data = create_test_user["user_data"]
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        response = api_client.login_user(login_data)
        assert response.json()["user"]["email"] == user_data["email"]
    
    @allure.title("Вход с неверным логином и паролем - статус 401")
    def test_login_with_wrong_credentials_status_code(self, api_client):
        login_data = {
            "email": "wrong_email@yandex.ru",
            "password": "wrong_password"
        }
        response = api_client.login_user(login_data)
        assert response.status_code == 401
    
    @allure.title("Вход с неверным логином и паролем - success false")
    def test_login_with_wrong_credentials_success(self, api_client):
        login_data = {
            "email": "wrong_email@yandex.ru",
            "password": "wrong_password"
        }
        response = api_client.login_user(login_data)
        assert response.json()["success"] == False
    
    @allure.title("Вход с неверным логином и паролем - message")
    def test_login_with_wrong_credentials_message(self, api_client):
        login_data = {
            "email": "wrong_email@yandex.ru",
            "password": "wrong_password"
        }
        response = api_client.login_user(login_data)
        assert response.json()["message"] == MESSAGE_INCORRECT_CREDENTIALS
        