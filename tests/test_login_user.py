import allure

@allure.suite("Тестирование Пользователей")
@allure.sub_suite("Логин пользователя")
class TestLoginUser:

    @allure.title("Логин под существующим пользователем")
    def test_login_success(self, auth_client, registered_user):
        payload = {
            "email": registered_user["data"]["email"],
            "password": registered_user["data"]["password"]
        }
        response = auth_client.login_user(payload)
        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Логин с неверным логином и паролем")
    def test_login_invalid_credentials(self, auth_client):
        payload = {"email": "wrong_email_not_exist@ya.ru", "password": "wrong_password"}
        response = auth_client.login_user(payload)
        assert response.status_code == 401
        assert response.json()["message"] == "email or password are incorrect"