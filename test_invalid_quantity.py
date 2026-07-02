from bot.orders import OrderManager

manager = OrderManager()

try:
    response = manager.place_market_order(
        symbol="BTCUSDT",
        side="BUY",
        quantity=-1
    )

except Exception as e:
    print(e)