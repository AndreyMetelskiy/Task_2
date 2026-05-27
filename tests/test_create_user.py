import pytest
import allure

@allure.suite("Тестирование Пользователей")
@allure.sub_suite("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, auth_client, random_user_data):
        response = auth_client.register_user(random_user_data)
        assert response.status_code == 200
        assert response.json()["success"] is True
        

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_user_already_exists(self, auth_client, registered_user):
        response = auth_client.register_user(registered_user["data"])
        assert response.status_code == 403
        assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field(self, auth_client, random_user_data, missing_field):
        random_user_data.pop(missing_field)
        response = auth_client.register_user(random_user_data)
        assert response.status_code == 403
        assert response.json()["message"] == "Email, password and name are required fields"