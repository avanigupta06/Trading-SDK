from app.storage.memory_db import PORTFOLIO

def update_portfolio(trade, side):
    symbol = trade["symbol"]
    qty = trade["quantity"]
    price = trade["price"]

    holding = PORTFOLIO.get(symbol, {
        "symbol": symbol,
        "quantity": 0,
        "averagePrice": 0.0,
        "currentValue": 0.0
    })

    if side == "BUY":
        total_cost = (holding["quantity"] * holding["averagePrice"]) + (qty * price)
        holding["quantity"] += qty
        holding["averagePrice"] = total_cost / holding["quantity"]

    elif side == "SELL":
        holding["quantity"] -= qty
        if holding["quantity"] < 0:
            holding["quantity"] = 0

    holding["currentValue"] = holding["quantity"] * price
    PORTFOLIO[symbol] = holding
