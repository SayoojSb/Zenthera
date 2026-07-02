VALID_SIDES = {"BUY", "SELL"}


def validate_symbol(symbol: str):
    if not symbol.endswith("USDT"):
        raise ValueError(
            "Only USDT trading pairs are supported."
        )


def validate_side(side: str):
    if side.upper() not in VALID_SIDES:
        raise ValueError(
            "Side must be BUY or SELL."
        )


def validate_quantity(quantity):
    quantity = float(quantity)

    if quantity <= 0:
        raise ValueError(
            "Quantity must be greater than zero."
        )


def validate_price(price):
    price = float(price)

    if price <= 0:
        raise ValueError(
            "Price must be greater than zero."
        )