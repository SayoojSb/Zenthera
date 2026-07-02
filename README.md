# Zenthera Trading Bot

> Automated Binance Futures trading bot — Built with Python and python-binance

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python)](https://python.org)
[![python-binance](https://img.shields.io/badge/python--binance-1.0.37-F0B90B?logo=binance)](https://python-binance.readthedocs.io)
[![argparse](https://img.shields.io/badge/CLI-argparse-009688)](https://docs.python.org/3/library/argparse.html)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Environment Variables](#environment-variables)
- [Usage](#usage)
- [CLI Reference](#cli-reference)
- [Project Structure](#project-structure)
- [Validation Rules](#validation-rules)
- [Logging](#logging)
- [Testnet Integration Notes](#testnet-integration-notes)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

**Zenthera** is a Python-based automated trading bot for Binance Futures. It provides a clean, modular interface for placing and managing futures orders programmatically.

✅ Place market and limit futures orders  
✅ Built-in input validation for all order parameters  
✅ Structured file-based logging  
✅ Secure credential loading via `.env`  
✅ Clean separation of concerns — client, orders, validators  
✅ CLI interface powered by Typer  
✅ Debug and diagnostic utilities included  

---

## Features

### Order Management
- **Market Orders** — instant execution at current price
- **Limit Orders** — execute at a specified price with GTC time-in-force
- **Futures API** — all orders routed through Binance Futures endpoints

### Validation
- Symbol must be a USDT trading pair (e.g. `BTCUSDT`)
- Side must be `BUY` or `SELL`
- Quantity must be a positive number
- Price must be a positive number (limit orders)

### Authentication
- API key and secret loaded securely from `.env`
- Credentials validated on client initialization
- Errors raised early with clear messages

### Logging
- All order activity written to `logs/trading_bot.log`
- Structured format with timestamp, level, and message
- Errors and exceptions captured with full context

### CLI
- Command-line interface via Typer (in progress)
- Rich terminal output for readable feedback

---

## Tech Stack

```
Language:       Python 3.10+
Exchange API:   python-binance 1.0.37
Env Management: python-dotenv 1.2.2
CLI Framework:  typer 0.26.8
Terminal UI:    rich 15.0.0
HTTP Client:    requests 2.34.2
WebSockets:     websockets 16.0
Cryptography:   pycryptodome 3.23.0
```

---

## Installation

### Prerequisites

- Python 3.10 or higher
- A Binance account with Futures enabled
- API key and secret with Futures trading permissions

### Clone & Setup

```bash
# Clone repository
git clone https://github.com/SayoojSb/zenthera.git
cd zenthera

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# → Fill in your API_KEY and API_SECRET

# Test connection
python test_connection.py
```

---

## Environment Variables

Create a `.env` file in the project root:

```env
API_KEY=your_binance_api_key
API_SECRET=your_binance_api_secret
```

> **Never commit your `.env` file.** It is excluded via `.gitignore`.

### Getting API Credentials

1. Log in to [Binance](https://binance.com)
2. Go to **Profile → API Management**
3. Create a new API key
4. Enable **Futures Trading** permission
5. Copy the key and secret into your `.env`

---

## Usage

### Test API Connection

```bash
python test_connection.py
```

### Check Futures Balance

```bash
python check_balance.py
```

### Verify API Permissions

```bash
python check_permissions.py
```

### Place a Market Order

```bash
python test_market.py
```

### Place a Limit Order

```bash
python test_limit.py
```

### Debug Account Info

```bash
python debug_account.py
python debug_futures.py
```

### Using the CLI

```bash
# Place a market order
python cli.py market --symbol BTCUSDT --side BUY --quantity 0.001

# Place a limit order
python cli.py limit --symbol BTCUSDT --side SELL --quantity 0.001 --price 120000

# Get help
python cli.py --help
python cli.py market --help
python cli.py limit --help
```

The CLI prints a formatted request summary before execution and a response summary on success:

```
Order Request Summary
---------------------
Symbol:   BTCUSDT
Side:     BUY
Type:     MARKET
Quantity: 0.001
Price:    N/A

Order Response
--------------
Order ID:          123456789
Status:            FILLED
Executed Quantity: 0.001
Average Price:     65432.10
```

On failure:

```
Order Status: FAILED
Reason:       Binance API Error [-2019]: Margin is insufficient.
```

### Using OrderManager in Code

```python
from bot.orders import OrderManager

manager = OrderManager()

# Market order
manager.place_market_order(
    symbol="BTCUSDT",
    side="BUY",
    quantity=0.001
)

# Limit order
manager.place_limit_order(
    symbol="BTCUSDT",
    side="BUY",
    quantity=0.005,
    price="50000"
)
```

---

## Project Structure

```
zenthera/
├── bot/
│   ├── __init__.py             # Package init
│   ├── client.py               # Binance API client wrapper
│   ├── orders.py               # Market & limit order logic
│   ├── validators.py           # Input validation helpers
│   └── logging_config.py       # Logging setup
│
├── logs/
│   └── trading_bot.log         # Runtime logs (auto-created)
│
├── cli.py                      # CLI entry point (Typer)
├── check_balance.py            # Check USDT futures balance
├── check_permissions.py        # Verify API key permissions
├── debug_account.py            # Debug auth & wallet balance
├── debug_futures.py            # Debug futures account access
├── test_connection.py          # Test API connectivity
├── test_futures_access.py      # Test futures account access
├── test_market.py              # Place a test market order
├── test_limit.py               # Place a test limit order
├── test_validation.py          # Test validation logic
├── test_invalid_symbol.py      # Test invalid symbol rejection
├── test_invalid_side.py        # Test invalid side rejection
├── test_invalid_quantity.py    # Test invalid quantity rejection
│
├── .env                        # API credentials (never commit)
├── .env.example                # Example env file
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Validation Rules

| Field    | Rule                                         |
|----------|----------------------------------------------|
| Symbol   | Must end with `USDT` (e.g. `BTCUSDT`)       |
| Side     | Must be `BUY` or `SELL`                     |
| Quantity | Must be a positive number greater than zero  |
| Price    | Must be a positive number (limit orders only)|

Validation errors raise a `ValueError` with a descriptive message before any API call is made.

---

## Logging

All activity is written to `logs/trading_bot.log`:

```
2025-01-01 12:00:00 | INFO  | Zenthera | Binance client initialized successfully.
2025-01-01 12:00:01 | INFO  | Zenthera | Placing MARKET order | Symbol=BTCUSDT Side=BUY Qty=0.001
2025-01-01 12:00:02 | INFO  | Zenthera | MARKET order placed successfully. Order ID: 123456789
```

Log levels used:
- `INFO` — normal operations (client init, order placed)
- `ERROR` — Binance API errors with code and message
- `EXCEPTION` — unexpected errors with full traceback

---

## CLI Reference

`cli.py` is a standalone command-line interface built with Python's stdlib `argparse`. It wraps the existing `OrderManager` and adds formatted terminal output.

### Market Order

```bash
python cli.py market --symbol <SYMBOL> --side <BUY|SELL> --quantity <QTY>
```

| Argument     | Required | Description                   |
|--------------|----------|-------------------------------|
| `--symbol`   | ✅       | Trading pair, e.g. `BTCUSDT`  |
| `--side`     | ✅       | `BUY` or `SELL`               |
| `--quantity` | ✅       | Positive float, e.g. `0.001`  |

### Limit Order

```bash
python cli.py limit --symbol <SYMBOL> --side <BUY|SELL> --quantity <QTY> --price <PRICE>
```

| Argument     | Required | Description                   |
|--------------|----------|-------------------------------|
| `--symbol`   | ✅       | Trading pair, e.g. `BTCUSDT`  |
| `--side`     | ✅       | `BUY` or `SELL`               |
| `--quantity` | ✅       | Positive float, e.g. `0.001`  |
| `--price`    | ✅       | Positive float, e.g. `120000` |

### Exit Codes

| Code | Meaning                                 |
|------|-----------------------------------------|
| `0`  | Order placed successfully               |
| `1`  | Validation error, API error, or unknown |

---

## Testnet Integration Notes

This project was originally designed and tested against the **Binance Futures Testnet**, and significant effort was spent on that integration. The following is an honest account of what happened and the current state of testnet compatibility.

### What Was Attempted

- Binance Futures Testnet API keys were generated at [testnet.binancefuture.com](https://testnet.binancefuture.com)
- The `python-binance` client was configured with `testnet=True` and the Futures Testnet base URL
- Authentication requests were signed correctly using HMAC-SHA256

### The Problem Encountered

The Binance Futures Testnet exhibited persistent and inconsistent authentication errors (HTTP 401 / API code `-1022: Signature invalid`) that could not be reliably reproduced or resolved. These errors occurred even with correctly signed requests and freshly generated API keys. This is a known instability of the Testnet environment — key expiry, clock drift handling, and endpoint availability on Testnet are significantly less reliable than on production.

### Current State

To validate the full order placement workflow (market orders, limit orders, error handling, logging), **production Binance Futures endpoints were used temporarily** in a controlled manner with minimal quantities.

### Switching Back to Testnet

The architecture is fully compatible with Testnet. Only the `Client` constructor in `bot/client.py` needs to change — no other files are affected:

```python
# Production (current default)
self.client = Client(api_key=api_key, api_secret=api_secret)

# Testnet — swap in when using Testnet API keys
self.client = Client(
    api_key=api_key,
    api_secret=api_secret,
    testnet=True
)
self.client.FUTURES_URL = "https://testnet.binancefuture.com"
```

`orders.py`, `validators.py`, and `cli.py` require zero changes for Testnet.

---

## Contributing

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/your-feature`)
3. **Commit your changes** (`git commit -m 'feat: add your feature'`)
4. **Push to the branch** (`git push origin feature/your-feature`)
5. **Open a Pull Request**

### Code Style
- Keep modules focused and single-purpose
- Validate all inputs before making API calls
- Log all significant operations and errors
- Follow existing naming and structure patterns

---

## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## Contributors

- **Sayooj SB** - Developer  
  GitHub: [@SayoojSb](https://github.com/SayoojSb)

---

## Support

- **Issues:** [GitHub Issues](https://github.com/SayoojSb/zenthera/issues)
- **Binance API Docs:** [binance-docs.github.io](https://binance-docs.github.io/apidocs/futures/en/)
- **python-binance Docs:** [python-binance.readthedocs.io](https://python-binance.readthedocs.io)

---

<div align="center">

**Made with ❤️ by developers, for developers**

[⬆ Back to Top](#-zenthera-trading-bot)

</div>
