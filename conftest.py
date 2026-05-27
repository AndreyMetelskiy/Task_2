import pytest
import random
import string
from api.auth_client import AuthClient
from api.order_client import OrderClient

@pytest.fixture(scope="function")
def order_client():
    """Инициализирует API-клиент для работы с заказами"""
    return OrderClient()

@pytest.fixture(scope="function")
def valid_ingredients(order_client):
    """Динамически запрашивает у сервера актуальные ID ингредиентов перед тестом"""
    response = order_client.get_ingredients()
    assert response.status_code == 200, "Не удалось получить список ингредиентов"
    
    ingredients_data = response.json().get("data", [])
    assert len(ingredients_data) >= 2, "На сервере недостаточно ингредиентов для теста"
    
    # Берем ID первых двух ингредиентов из ответа бэкенда
    return [ingredients_data[0]["_id"], ingredients_data[1]["_id"]]


@pytest.fixture(scope="function")
def auth_client():
    return AuthClient()

@pytest.fixture(scope="function")
def random_user_data():
    rand = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return {
        "email": f"autotest_{rand}@yandex.ru",
        "password": f"Pass_{rand}",
        "name": f"User_{rand}"
    }

@pytest.fixture(scope="function")
def registered_user(auth_client, random_user_data):
    response = auth_client.register_user(random_user_data)
    token = response.json().get("accessToken")
    
    yield {
        "data": random_user_data,
        "token": token
    }
    
    if token:
        auth_client.delete_user(token)
