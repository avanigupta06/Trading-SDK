import uuid
from app.storage.memory_db import ORDERS, INSTRUMENTS
from app.utils.validators import validate_order
from app.services.trade_service import create_trade
from app.services.portfolio_service import update_portfolio

def place_order(order_request):
    validate_order(order_request)

    instrument = next(
        i for i in INSTRUMENTS if i["symbol"] == order_request.symbol
    )

    execution_price = (
        instrument["lastTradedPrice"]
        if order_request.orderType == "MARKET"
        else order_request.price
    )

    order_id = str(uuid.uuid4())

    order = {
        "orderId": order_id,
        "symbol": order_request.symbol,
        "side": order_request.side,
        "orderType": order_request.orderType,
        "quantity": order_request.quantity,
        "price": execution_price,
        "status": "EXECUTED"
    }

    ORDERS[order_id] = order

    trade = create_trade(order, execution_price)
    update_portfolio(trade, order_request.side)

    return order
