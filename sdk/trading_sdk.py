import requests

class TradingSDK:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def get_instruments(self):
        return requests.get(f"{self.base_url}/instruments").json()

    def place_order(self, payload: dict):
        return requests.post(f"{self.base_url}/orders", json=payload).json()

    def get_order(self, order_id: str):
        return requests.get(f"{self.base_url}/orders/{order_id}").json()

    def get_trades(self):
        return requests.get(f"{self.base_url}/trades").json()

    def get_portfolio(self):
        return requests.get(f"{self.base_url}/portfolio").json()
