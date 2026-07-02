from bot.orders import OrderManager

manager = OrderManager()

try:
    manager.place_market_order(
        symbol="BTC",
        side="BUY",
        quantity=1
    )

except Exception as e:
    print(e)