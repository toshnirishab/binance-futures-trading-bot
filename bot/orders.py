from binance.exceptions import BinanceAPIException, BinanceOrderException

from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger()


class OrderManager:
    """
    Handles all Binance Futures order operations.
    """

    def __init__(self):
        self.client = BinanceClient().get_client()

    def place_market_order(self, symbol, side, quantity):
        """
        Place a MARKET order.
        """
        try:
            logger.info(
                f"MARKET ORDER | Symbol={symbol}, Side={side}, Quantity={quantity}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logger.info(f"Response: {response}")

            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e}")
            raise

        except BinanceOrderException as e:
            logger.error(f"Order Error: {e}")
            raise

        except Exception as e:
            logger.error(f"Unexpected Error: {e}")
            raise

    def place_limit_order(self, symbol, side, quantity, price):
        """
        Place a LIMIT order.
        """
        try:
            logger.info(
                f"LIMIT ORDER | Symbol={symbol}, Side={side}, Quantity={quantity}, Price={price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logger.info(f"Response: {response}")

            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e}")
            raise

        except BinanceOrderException as e:
            logger.error(f"Order Error: {e}")
            raise

        except Exception as e:
            logger.error(f"Unexpected Error: {e}")
            raise