from app.storage.memory_db import INSTRUMENTS

def validate_order(order):
    if order.quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if order.orderType == "LIMIT" and order.price is None:
        raise ValueError("Price is required for LIMIT orders")

    symbols = [i["symbol"] for i in INSTRUMENTS]
    if order.symbol not in symbols:
        raise ValueError("Invalid trading symbol")
