from bot.client import BinanceClient
from binance.exceptions import BinanceAPIException

client = BinanceClient().get_client()

try:
    balances = client.futures_account_balance()

    print("✅ Futures access successful")

    for asset in balances:
        if float(asset["balance"]) > 0:
            print(asset)

except BinanceAPIException as e:
    print(
        f"Binance API Error | Code: {e.code} | Message: {e.message}"
    )

except Exception as e:
    print(e)