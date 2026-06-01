import random
import time

def market_order(client, symbol, side, quantity):
    return {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity,
        "orderId": random.randint(10000, 99999),
        "status": "FILLED",
        "avgPrice": round(random.uniform(60000, 70000), 2),
        "time": time.time()
    }


def limit_order(client, symbol, side, quantity, price):
    return {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "orderId": random.randint(10000, 99999),
        "status": "NEW",
        "time": time.time()
    }