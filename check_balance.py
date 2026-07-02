from bot.client import BinanceClient

client = BinanceClient().get_client()

balances = client.futures_account_balance()

for asset in balances:
    if asset["asset"] == "USDT":
        print(asset)