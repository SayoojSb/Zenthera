from binance.exceptions import BinanceAPIException

from bot.client import BinanceClient
from bot.logging_config import logger
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_quantity,
    validate_price
)


class OrderManager:
    def __init__(self):
        self.client = BinanceClient().get_client()

    def place_market_order(self, symbol, side, quantity):

        validate_symbol(symbol)
        validate_side(side)
        validate_quantity(quantity)

        try:
            logger.info(
                f"Placing MARKET order | "
                f"Symbol={symbol} Side={side} Qty={quantity}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
                recvWindow=5000
            )

            logger.info(
                f"MARKET order placed successfully. "
                f"Order ID: {response.get('orderId')}"
            )

            return response

        except BinanceAPIException as e:

            logger.error(
                f"Binance API Error | "
                f"Code={e.code} "
                f"Message={e.message}"
            )

            raise

        except Exception as e:

            logger.exception(
                f"Unexpected Error while placing MARKET order: {e}"
            )

            raise

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        validate_symbol(symbol)
        validate_side(side)
        validate_quantity(quantity)
        validate_price(price)

        try:

            logger.info(
                f"Placing LIMIT order | "
                f"Symbol={symbol} Side={side} "
                f"Qty={quantity} Price={price}"
            )

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC",
                recvWindow=5000
            )

            logger.info(
                f"LIMIT order placed successfully. "
                f"Order ID: {response.get('orderId')}"
            )

            return response

        except BinanceAPIException as e:

            logger.error(
                f"Binance API Error | "
                f"Code={e.code} "
                f"Message={e.message}"
            )

            raise

        except Exception as e:

            logger.exception(
                f"Unexpected Error while placing LIMIT order: {e}"
            )

            raise