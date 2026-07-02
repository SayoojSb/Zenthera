from bot.orders import OrderManager

manager = OrderManager()

try:
    response = manager.place_market_order(
        symbol="BTCUSDT",
        side="HOLD",
        quantity=0.001
    )

except Exception as e:
    print(e)