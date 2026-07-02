from bot.client import BinanceClient

client = BinanceClient()

try:
    account = client.get_account_info()

    print("✅ Authentication Successful")
    print("Wallet Balance:", account["totalWalletBalance"])

except Exception as e:
    print("❌ Authentication Failed")
    print(e)