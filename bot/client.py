import os
import logging

from dotenv import load_dotenv
from binance.client import Client

# Load environment variables from .env
load_dotenv()

logger = logging.getLogger(__name__)


class BinanceClient:
    """
    Wrapper class for Binance Futures Testnet client.
    """

    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")

        if not self.api_key or not self.api_secret:
            logger.warning("API credentials not found in .env file")

        try:
            # Create Binance Client
            self.client = Client(
                api_key=self.api_key,
                api_secret=self.api_secret,
                testnet=True
            )

            # Binance Futures Testnet URL
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

            logger.info("Binance Testnet Client initialized successfully.")

        except Exception as e:
            logger.error(f"Failed to initialize Binance Client: {e}")
            raise

    def get_client(self):
        """
        Returns Binance client object.
        """
        return self.client
