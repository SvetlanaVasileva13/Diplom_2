import allure
import requests
from data import BASE_URL, REGISTER_ENDPOINT, LOGIN_ENDPOINT, ORDERS_ENDPOINT, INGREDIENTS_ENDPOINT


class ApiClient:
    
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
    
    @allure.step("Регистрация пользователя")
    def register_user(self, user_data):
        url = f"{self.base_url}{REGISTER_ENDPOINT}"
        response = requests.post(url, json=user_data)
        return response
    
    @allure.step("Вход в систему")
    def login_user(self, login_data):
        url = f"{self.base_url}{LOGIN_ENDPOINT}"
        response = requests.post(url, json=login_data)
        return response
    
    @allure.step("Получение списка ингредиентов")
    def get_ingredients(self):
        url = f"{self.base_url}{INGREDIENTS_ENDPOINT}"
        response = requests.get(url)
        return response
    
    @allure.step("Создание заказа")
    def create_order(self, order_data, access_token=None):
        url = f"{self.base_url}{ORDERS_ENDPOINT}"
        headers = {}
        if access_token:
            headers["Authorization"] = access_token
        response = requests.post(url, json=order_data, headers=headers)
        return response
    