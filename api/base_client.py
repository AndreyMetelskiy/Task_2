import requests
import allure
from data.config import Config

class BaseClient:
    def __init__(self):
        self.base_url = Config.BASE_URL

    def _get(self, endpoint, headers=None):
        with allure.step(f"GET запрос на {endpoint}"):
            return requests.get(f"{self.base_url}{endpoint}", headers=headers)

    def _post(self, endpoint, json_data=None, headers=None):
        with allure.step(f"POST запрос на {endpoint}"):
            return requests.post(f"{self.base_url}{endpoint}", json=json_data, headers=headers)

    def _patch(self, endpoint, json_data=None, headers=None):
        with allure.step(f"PATCH запрос на {endpoint}"):
            return requests.patch(f"{self.base_url}{endpoint}", json=json_data, headers=headers)

    def _delete(self, endpoint, headers=None):
        with allure.step(f"DELETE запрос на {endpoint}"):
            return requests.delete(f"{self.base_url}{endpoint}", headers=headers)