from bot.client import BinanceClient

try:
    client = BinanceClient().get_client()

    account = client.futures_account_balance()

    print("SUCCESS")
    print(account)

except Exception as e:
    print(e)