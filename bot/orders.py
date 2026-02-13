from .client import BinanceFuturesClient
from .logging_config import setup_logger

logger = setup_logger()


class OrderService:
    def __init__(self):
        self.client = BinanceFuturesClient().get_client()

    # -------------------------
    # PLACE ORDER
    # -------------------------
    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            logger.info(
                f"Placing order | Symbol={symbol} Side={side} Type={order_type} Qty={quantity} Price={price}"
            )

            if order_type == "MARKET":
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity,
                )
            else:
                response = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type=order_type,
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC",
                )

            logger.info(f"Order Response: {response}")
            return response

        except Exception as e:
            logger.error(f"Order placement failed: {e}")
            raise

    # -------------------------
    # GET MARK PRICE
    # -------------------------
    def get_mark_price(self, symbol):
        try:
            price_info = self.client.futures_mark_price(symbol=symbol)
            logger.info(f"Fetched mark price for {symbol}")
            return price_info["markPrice"]
        except Exception as e:
            logger.error(f"Failed to fetch mark price: {e}")
            raise

    # -------------------------
    # CHECK ORDER STATUS
    # -------------------------
    def get_order_status(self, symbol, order_id):
        try:
            response = self.client.futures_get_order(
                symbol=symbol,
                orderId=order_id,
            )
            logger.info(f"Fetched order status for {order_id}")
            return response
        except Exception as e:
            logger.error(f"Failed to fetch order status: {e}")
            raise

    # -------------------------
    # CANCEL ORDER
    # -------------------------
    def cancel_order(self, symbol, order_id):
        try:
            response = self.client.futures_cancel_order(
                symbol=symbol,
                orderId=order_id,
            )
            logger.info(f"Cancelled order {order_id}")
            return response
        except Exception as e:
            logger.error(f"Failed to cancel order: {e}")
            raise