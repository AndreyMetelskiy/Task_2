from api.base_client import BaseClient
from data.config import Endpoints

class OrderClient(BaseClient):
    
    def get_ingredients(self):
        return self._get(Endpoints.INGREDIENTS)

    def create_order(self, payload, token=None):
        headers = {"Authorization": token} if token else {}
        return self._post(Endpoints.ORDERS, json_data=payload, headers=headers)

    def get_user_orders(self, token=None):
        headers = {"Authorization": token} if token else {}
        return self._get(Endpoints.ORDERS, headers=headers)