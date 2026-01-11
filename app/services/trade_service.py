import uuid
from datetime import datetime
from app.storage.memory_db import TRADES

def create_trade(order, execution_price):
    trade = {
        "tradeId": str(uuid.uuid4()),
        "orderId": order["orderId"],
        "symbol": order["symbol"],
        "quantity": order["quantity"],
        "price": execution_price,
        "timestamp": datetime.utcnow()
    }
    TRADES.append(trade)
    return trade
