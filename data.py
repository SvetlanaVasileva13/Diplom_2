# Базовый URL сервиса
BASE_URL = "https://stellarburgers.education-services.ru"

# Эндпоинты
REGISTER_ENDPOINT = "/api/auth/register"
LOGIN_ENDPOINT = "/api/auth/login"
LOGOUT_ENDPOINT = "/api/auth/logout"
ORDERS_ENDPOINT = "/api/orders"
INGREDIENTS_ENDPOINT = "/api/ingredients"

# Тестовые данные
TEST_USER = {
    "email": "test_user_123@yandex.ru",
    "password": "password123",
    "name": "TestUser"
}

# Сообщения об ошибках
MESSAGE_USER_EXISTS = "User already exists"
MESSAGE_REQUIRED_FIELDS = "Email, password and name are required fields"
MESSAGE_INCORRECT_CREDENTIALS = "email or password are incorrect"
MESSAGE_INGREDIENTS_REQUIRED = "Ingredient ids must be provided"
MESSAGE_UNAUTHORIZED = "You should be authorised"
