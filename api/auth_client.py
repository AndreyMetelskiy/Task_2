from api.base_client import BaseClient
from data.config import Endpoints

class AuthClient(BaseClient):
    def register_user(self, payload):
        return self._post(Endpoints.REGISTER, json_data=payload)

    def login_user(self, payload):
        return self._post(Endpoints.LOGIN, json_data=payload)

    def update_user_data(self, payload, token=None):
        headers = {"Authorization": token} if token else {}
        return self._patch(Endpoints.USER, json_data=payload, headers=headers)

    def delete_user(self, token):
        headers = {"Authorization": token}
        return self._delete(Endpoints.USER, headers=headers)