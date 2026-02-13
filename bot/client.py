import os
from dotenv import load_dotenv
from binance.client import Client
from .logging_config import setup_logger

load_dotenv()

logger = setup_logger()


class BinanceFuturesClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("API credentials not found in environment variables.")

        try:
            self.client = Client(self.api_key, self.api_secret)
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
            logger.info("Binance Futures Testnet client initialized.")
        except Exception as e:
            logger.error(f"Client initialization failed: {e}")
            raise

    def get_client(self):
        return self.client