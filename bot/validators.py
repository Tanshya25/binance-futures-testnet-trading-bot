class ValidationError(Exception):
    pass


def validate_symbol(symbol: str):
    if not symbol:
        raise ValidationError("Symbol is required.")
    return symbol.upper()


def validate_side(side: str):
    if side.upper() not in ["BUY", "SELL"]:
        raise ValidationError("Side must be BUY or SELL.")
    return side.upper()


def validate_order_type(order_type: str):
    if order_type.upper() not in ["MARKET", "LIMIT"]:
        raise ValidationError("Order type must be MARKET or LIMIT.")
    return order_type.upper()


def validate_quantity(quantity):
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValidationError("Quantity must be greater than 0.")
        return qty
    except ValueError:
        raise ValidationError("Quantity must be numeric.")


def validate_price(price, order_type):
    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price required for LIMIT order.")
        try:
            p = float(price)
            if p <= 0:
                raise ValidationError("Price must be greater than 0.")
            return p
        except ValueError:
            raise ValidationError("Price must be numeric.")
    return None