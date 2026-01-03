from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
import logging
from config import API_KEY, API_SECRET, BASE_URL
from logger import setup_logger

logger = setup_logger()


class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)

        if testnet:
            self.client.FUTURES_URL = BASE_URL

        logger.info("Bot initialized with Binance Futures Testnet")

    def place_market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logger.info(f"Market Order Success: {order}")
            return order

        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Market Order Failed: {e}")
            return None

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
            logger.info(f"Limit Order Success: {order}")
            return order

        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Limit Order Failed: {e}")
            return None

    # ✅ BONUS: Stop-Limit Order
    def place_stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                stopPrice=stop_price,
                price=limit_price,
                timeInForce="GTC"
            )
            logger.info(f"Stop-Limit Order Success: {order}")
            return order

        except (BinanceAPIException, BinanceOrderException) as e:
            logger.error(f"Stop-Limit Order Failed: {e}")
            return None


def get_user_input():
    symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper()
    side = input("Buy or Sell: ").upper()

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    order_type = input("Order Type (MARKET / LIMIT / STOP): ").upper()
    quantity = float(input("Quantity: "))

    return symbol, side, order_type, quantity


if __name__ == "__main__":
    bot = BasicBot(API_KEY, API_SECRET)

    try:
        symbol, side, order_type, quantity = get_user_input()

        if order_type == "MARKET":
            result = bot.place_market_order(symbol, side, quantity)

        elif order_type == "LIMIT":
            price = input("Limit Price: ")
            result = bot.place_limit_order(symbol, side, quantity, price)

        elif order_type == "STOP":
            stop_price = input("Stop Price: ")
            limit_price = input("Limit Price: ")
            result = bot.place_stop_limit_order(
                symbol, side, quantity, stop_price, limit_price
            )

        else:
            print("Invalid Order Type")
            exit()

        if result:
            print("\n✅ Order Placed Successfully")
            print("Order ID:", result["orderId"])
            print("Status:", result["status"])
        else:
            print("\n❌ Order Failed")

    except Exception as e:
        logger.error(f"Application Error: {e}")
        print("Error:", e)
