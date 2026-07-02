"""
cli.py — Command-line interface for Zenthera Trading Bot

Usage:
    python cli.py market --symbol BTCUSDT --side BUY --quantity 0.001
    python cli.py limit  --symbol BTCUSDT --side SELL --quantity 0.001 --price 120000

Design decisions:
  - Uses stdlib argparse only (no new dependencies).
  - Delegates all business logic to the existing OrderManager.
  - Delegates all validation to the existing validators (raised as ValueError).
  - Does not duplicate any logic from bot/.
  - Exits with code 1 on any failure so callers / scripts can detect errors.
"""

import argparse
import sys

from binance.exceptions import BinanceAPIException

from bot.orders import OrderManager


# Output helpers

def print_request_summary(symbol: str, side: str, order_type: str,
                           quantity: float, price: str = "N/A") -> None:
    print()
    print("Order Request Summary")
    print("---------------------")
    print(f"Symbol:   {symbol}")
    print(f"Side:     {side}")
    print(f"Type:     {order_type}")
    print(f"Quantity: {quantity}")
    print(f"Price:    {price}")
    print()


def print_response_summary(response: dict) -> None:
    print("Order Response")
    print("--------------")
    print(f"Order ID:          {response.get('orderId', 'N/A')}")
    print(f"Status:            {response.get('status', 'N/A')}")
    print(f"Executed Quantity: {response.get('executedQty', 'N/A')}")
    print(f"Average Price:     {response.get('avgPrice', 'N/A')}")
    print()


def print_failure(reason: str) -> None:
    print()
    print("Order Status: FAILED")
    print(f"Reason:       {reason}")
    print()


# Subcommand handlers

def handle_market(args: argparse.Namespace) -> None:
    """Handle the 'market' subcommand."""
    print_request_summary(
        symbol=args.symbol,
        side=args.side.upper(),
        order_type="MARKET",
        quantity=args.quantity,
    )

    try:
        manager = OrderManager()
        response = manager.place_market_order(
            symbol=args.symbol,
            side=args.side.upper(),
            quantity=args.quantity,
        )
        print_response_summary(response)

    except ValueError as e:
        # Validation errors from validators.py
        print_failure(str(e))
        sys.exit(1)

    except BinanceAPIException as e:
        print_failure(f"Binance API Error [{e.code}]: {e.message}")
        sys.exit(1)

    except Exception as e:
        print_failure(str(e))
        sys.exit(1)


def handle_limit(args: argparse.Namespace) -> None:
    """Handle the 'limit' subcommand."""
    print_request_summary(
        symbol=args.symbol,
        side=args.side.upper(),
        order_type="LIMIT",
        quantity=args.quantity,
        price=str(args.price),
    )

    try:
        manager = OrderManager()
        response = manager.place_limit_order(
            symbol=args.symbol,
            side=args.side.upper(),
            quantity=args.quantity,
            price=str(args.price),
        )
        print_response_summary(response)

    except ValueError as e:
        print_failure(str(e))
        sys.exit(1)

    except BinanceAPIException as e:
        print_failure(f"Binance API Error [{e.code}]: {e.message}")
        sys.exit(1)

    except Exception as e:
        print_failure(str(e))
        sys.exit(1)


# Argument parser

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="cli.py",
        description="Zenthera Trading Bot — place Binance Futures orders from the CLI.",
    )

    subparsers = parser.add_subparsers(
        title="order type",
        dest="command",
        metavar="{market,limit}",
    )
    subparsers.required = True

    # --- market subcommand ---
    market_parser = subparsers.add_parser(
        "market",
        help="Place a market order",
    )
    market_parser.add_argument(
        "--symbol",
        required=True,
        metavar="SYMBOL",
        help="Trading pair symbol, e.g. BTCUSDT",
    )
    market_parser.add_argument(
        "--side",
        required=True,
        metavar="SIDE",
        choices=["BUY", "SELL", "buy", "sell"],
        help="Order side: BUY or SELL",
    )
    market_parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        metavar="QTY",
        help="Order quantity, e.g. 0.001",
    )
    market_parser.set_defaults(func=handle_market)

    # --- limit subcommand ---
    limit_parser = subparsers.add_parser(
        "limit",
        help="Place a limit order",
    )
    limit_parser.add_argument(
        "--symbol",
        required=True,
        metavar="SYMBOL",
        help="Trading pair symbol, e.g. BTCUSDT",
    )
    limit_parser.add_argument(
        "--side",
        required=True,
        metavar="SIDE",
        choices=["BUY", "SELL", "buy", "sell"],
        help="Order side: BUY or SELL",
    )
    limit_parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        metavar="QTY",
        help="Order quantity, e.g. 0.001",
    )
    limit_parser.add_argument(
        "--price",
        required=True,
        type=float,
        metavar="PRICE",
        help="Limit price, e.g. 120000",
    )
    limit_parser.set_defaults(func=handle_limit)

    return parser


# Entry point

def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
