import pytest
import random
import string
from data import BASE_URL
from api_client import ApiClient


@pytest.fixture
def api_client():
    return ApiClient(BASE_URL)


@pytest.fixture
def generate_unique_email():
    def _generate():
        random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
        return f"test_{random_string}@yandex.ru"
    return _generate


@pytest.fixture
def create_test_user(api_client, generate_unique_email):
    user_data = {
        "email": generate_unique_email(),
        "password": "password123",
        "name": "TestUser"
    }
    
    response = api_client.register_user(user_data)
    
    return {
        "user_data": user_data,
        "response": response,
        "access_token": response.json().get("accessToken"),
        "refresh_token": response.json().get("refreshToken")
    }


@pytest.fixture
def register_existing_user(api_client):
    user_data = {
        "email": "existing_user@yandex.ru",
        "password": "password123",
        "name": "ExistingUser"
    }
    
    api_client.register_user(user_data)
    
    return user_data
