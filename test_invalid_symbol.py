from bot.orders import OrderManager

manager = OrderManager()

try:
    manager.place_market_order(
        symbol="BTC",
        side="BUY",
        quantity=0.001
    )

except Exception as e:
    print(e)