import pytest
import requests
import random
import string
from data import BASE_URL, REGISTER_ENDPOINT, LOGIN_ENDPOINT


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def register_url(base_url):
    return f"{base_url}{REGISTER_ENDPOINT}"


@pytest.fixture
def login_url(base_url):
    return f"{base_url}{LOGIN_ENDPOINT}"


@pytest.fixture
def generate_unique_email():
    def _generate():
        random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
        return f"test_{random_string}@yandex.ru"
    return _generate


@pytest.fixture
def create_test_user(register_url, generate_unique_email):
    user_data = {
        "email": generate_unique_email(),
        "password": "password123",
        "name": "TestUser"
    }
    
    response = requests.post(register_url, json=user_data)
    
    return {
        "user_data": user_data,
        "response": response,
        "access_token": response.json().get("accessToken"),
        "refresh_token": response.json().get("refreshToken")
    }


@pytest.fixture
def register_existing_user(register_url):
    user_data = {
        "email": "existing_user@yandex.ru",
        "password": "password123",
        "name": "ExistingUser"
    }
    
    requests.post(register_url, json=user_data)
    
    return user_data
