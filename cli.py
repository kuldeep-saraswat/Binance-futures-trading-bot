import argparse
import os
from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.orders import execute_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)

load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", help="Price required for LIMIT orders")

    args = parser.parse_args()

    try:
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        price = None
        if order_type == "LIMIT":
            price = validate_price(args.price)

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise Exception("API credentials missing in .env file")

        client = BinanceFuturesClient(api_key, api_secret)

        print("\n===== ORDER REQUEST SUMMARY =====")
        print(f"Symbol      : {args.symbol}")
        print(f"Side        : {side}")
        print(f"Order Type  : {order_type}")
        print(f"Quantity    : {quantity}")
        if price:
            print(f"Price       : {price}")

        response = execute_order(
            client,
            args.symbol,
            side,
            order_type,
            quantity,
            price
        )

        print("\n===== ORDER RESPONSE =====")
        print(f"Order ID      : {response.get('orderId')}")
        print(f"Status        : {response.get('status')}")
        print(f"Executed Qty  : {response.get('executedQty')}")
        print(f"Avg Price     : {response.get('avgPrice', 'N/A')}")

        print("\nOrder placed successfully!")

    except Exception as e:
        print(f"\nError: {e}")

if __name__ == "__main__":
    main()
