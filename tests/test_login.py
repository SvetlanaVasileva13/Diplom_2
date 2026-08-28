import requests
import allure
from data import MESSAGE_INCORRECT_CREDENTIALS


class TestLogin:
    
    @allure.title("Вход под существующим пользователем")
    @allure.description("Проверка успешного логина с корректными данными")
    def test_login_existing_user(self, login_url, create_test_user):
        user_data = create_test_user["user_data"]
        
        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        
        response = requests.post(login_url, json=login_data)
        
        assert response.status_code == 200
        assert response.json()["success"] == True
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()
        assert response.json()["user"]["email"] == user_data["email"]
    
    @allure.title("Вход с неверным логином и паролем")
    @allure.description("Проверка ошибки при логине с некорректными данными")
    def test_login_with_wrong_credentials(self, login_url):
        login_data = {
            "email": "wrong_email@yandex.ru",
            "password": "wrong_password"
        }
        
        response = requests.post(login_url, json=login_data)
        
        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == MESSAGE_INCORRECT_CREDENTIALS
        