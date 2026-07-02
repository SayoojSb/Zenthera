from binance.client import Client
from dotenv import load_dotenv
import os

from bot.logging_config import logger

load_dotenv()


class BinanceClient:
    def __init__(self):
        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        if not api_key or not api_secret:
            logger.error("API credentials missing.")
            raise ValueError(
                "API credentials missing. Check your .env file."
            )

        self.client = Client(
            api_key=api_key,
            api_secret=api_secret
        )

        logger.info(
            "Binance client initialized successfully."
        )

    def get_client(self):
        return self.client