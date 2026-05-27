import pytest
import allure

@allure.suite("Тестирование Заказов")
class TestOrders:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_auth_with_ingredients(self, order_client, registered_user, valid_ingredients):
        payload = {"ingredients": valid_ingredients}
        response = order_client.create_order(payload, token=registered_user["token"])
        assert response.status_code == 200
        assert response.json()["success"] is True


    @allure.title("Создание заказа без авторизации")
    def test_create_order_unauthorized(self, order_client, valid_ingredients):
        payload = {"ingredients": valid_ingredients}
        response = order_client.create_order(payload, token=None)
        assert response.status_code == 200
        assert response.json()["success"] is True


    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_missing_ingredients(self, order_client, registered_user):
        payload = {"ingredients": []}
        response = order_client.create_order(payload, token=registered_user["token"])
        assert response.status_code == 400
        assert response.json()["message"] == "Ingredient ids must be provided"
        

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_invalid_hash(self, order_client, registered_user):
        payload = {"ingredients": ["invalid_hash_123"]}
        response = order_client.create_order(payload, token=registered_user["token"])
        assert response.status_code == 500
        

    @allure.title("Получение заказов конкретного авторизованного пользователя")
    def test_get_orders_authorized(self, order_client, registered_user):
        response = order_client.get_user_orders(token=registered_user["token"])
        assert response.status_code == 200
        assert response.json()["success"] is True
        

    @allure.title("Получение заказов конкретного неавторизованного пользователя")
    def test_get_orders_unauthorized(self, order_client):
        response = order_client.get_user_orders(token=None)
        assert response.status_code == 401
        assert response.json()["message"] == "You should be authorised"