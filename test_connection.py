from bot.client import BinanceClient

try:
    client = BinanceClient()

    server_time = client.get_server_time()

    print("✅ Connection Successful!")
    print(server_time)

except Exception as e:
    print(f"❌ Connection Failed: {e}")