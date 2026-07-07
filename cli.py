import argparse

from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading Symbol (Example: BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL"
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order Type"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order Quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Required for LIMIT orders"
    )

    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price)

        print("\n========== ORDER SUMMARY ==========")
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Type       : {order_type}")
        print(f"Quantity   : {quantity}")

        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders.")
            print(f"Price      : {price}")

        print("===================================\n")

        order_manager = OrderManager()

        if order_type == "MARKET":
            response = order_manager.place_market_order(
                symbol,
                side,
                quantity
            )
        else:
            response = order_manager.place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        print("\n✅ Order placed successfully!")
        print("-" * 40)
        print(f"Order ID      : {response.get('orderId')}")
        print(f"Client ID     : {response.get('clientOrderId')}")
        print(f"Symbol        : {response.get('symbol')}")
        print(f"Side          : {response.get('side')}")
        print(f"Order Type    : {response.get('type')}")
        print(f"Status        : {response.get('status')}")
        print(f"Quantity      : {response.get('origQty')}")
        print(f"Executed Qty  : {response.get('executedQty')}")
        print(f"Price         : {response.get('price')}")
        print(f"Average Price : {response.get('avgPrice')}")
        print("-" * 40)

    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()