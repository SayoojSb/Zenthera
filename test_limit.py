from bot.orders import OrderManager

manager = OrderManager()

try:
    response = manager.place_limit_order(
        symbol="BTCUSDT",
        side="BUY",
        quantity=0.005,
        price="10000"
    )

    print("\n✅ Order placed successfully!\n")
    print(response)

except Exception as e:
    print("\n❌ Order placement failed\n")
    print(e)