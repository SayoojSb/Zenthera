from bot.orders import OrderManager

manager = OrderManager()

try:
    response = manager.place_market_order(
        symbol="BTCUSDT",
        side="BUY",
        quantity=0.001
    )

    print("\n✅ Order placed successfully!\n")
    print(response)

except Exception as e:
    print("\n❌ Order placement failed\n")
    print(e)