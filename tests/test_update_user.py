import pytest
import allure

@allure.suite("Тестирование Пользователей")
@allure.sub_suite("Изменение данных пользователя")
class TestUpdateUser:

    @allure.title("Изменение данных авторизованного пользователя (любое поле)")
    @pytest.mark.parametrize("field, new_value", [
        ("email", "updated_email_new@yandex.ru"),
        ("name", "UpdatedName")
    ])
    def test_update_authorized_user(self, auth_client, registered_user, field, new_value):
        payload = {field: new_value}
        response = auth_client.update_user_data(payload, token=registered_user["token"])
        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"][field] == new_value.lower() if field == "email" else new_value


    @allure.title("Изменение данных неавторизованного пользователя (любое поле возвращает ошибку)")
    @pytest.mark.parametrize("field, new_value", [
        ("email", "unauth_update@yandex.ru"),
        ("name", "UnauthName")
    ])
    def test_update_unauthorized_user_fails(self, auth_client, field, new_value):
        payload = {field: new_value}
        response = auth_client.update_user_data(payload, token=None)
        assert response.status_code == 401
        assert response.json()["message"] == "You should be authorised"