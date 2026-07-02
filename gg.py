from binance.client import Client
from binance.exceptions import BinanceAPIException
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

client = Client(API_KEY, API_SECRET)

# Important for Futures Testnet


try:
    order = client.futures_create_order(
        symbol="BTCUSDT",
        side="BUY",
        type="MARKET",
        quantity=0.001
    )

    print("Order placed successfully!")
    print(order)


except BinanceAPIException as e:
    print(f"API Error: {e}")
    print(f"Status Code: {e.status_code}")
    print(f"Message: {e.message}")
    print(len(API_KEY))
    print(len(API_SECRET))

except Exception as e:
    print(f"General Error: {e}")
