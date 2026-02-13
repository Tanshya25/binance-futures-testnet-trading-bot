import argparse
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    ValidationError,
)
from bot.orders import OrderService


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=False)
    parser.add_argument("--type", required=False)
    parser.add_argument("--quantity", required=False)
    parser.add_argument("--price", required=False)

    parser.add_argument("--check", action="store_true", help="Check order status")
    parser.add_argument("--cancel", action="store_true", help="Cancel order")
    parser.add_argument("--order_id", required=False)

    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        service = OrderService()

        # --------------------------------
        # CHECK ORDER STATUS
        # --------------------------------
        if args.check:
            if not args.order_id:
                print("❌ Order ID required for status check.")
                return

            status = service.get_order_status(symbol, args.order_id)

            print("\n===== Order Status =====")
            print(f"Order ID: {status.get('orderId')}")
            print(f"Status: {status.get('status')}")
            print(f"Executed Qty: {status.get('executedQty')}")
            print(f"Avg Price: {status.get('avgPrice')}")
            print("=========================")
            return

        # --------------------------------
        # CANCEL ORDER
        # --------------------------------
        if args.cancel:
            if not args.order_id:
                print("❌ Order ID required to cancel.")
                return

            result = service.cancel_order(symbol, args.order_id)

            print("\n===== Cancel Result =====")
            print(f"Order ID: {result.get('orderId')}")
            print(f"Status: {result.get('status')}")
            print("=========================")
            return

        # --------------------------------
        # PLACE NEW ORDER (default)
        # --------------------------------
        if not args.side or not args.type or not args.quantity:
            print("❌ Missing required arguments for placing order.")
            return

        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print("\n===== Order Request Summary =====")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        print(f"Price: {price}")
        print("=================================\n")

        response = service.place_order(
            symbol, side, order_type, quantity, price
        )

        print("===== Order Response =====")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice')}")
        print("===========================")

        print("\n✅ Order placed successfully!")

    except ValidationError as ve:
        print(f"Validation Error: {ve}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()