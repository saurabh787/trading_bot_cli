import typer
from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

app = typer.Typer()


@app.callback()
def main():
    """Binance Futures Trading Bot CLI."""
    return


@app.command()
def trade(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None
):
    try:
        symbol = symbol.upper()
        side = side.upper()
        order_type = order_type.upper()

        validate_symbol(symbol)
        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(quantity)
        validate_price(order_type, price)

        print("\nOrder Request:")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if order_type == "LIMIT":
            print(f"Price: {price}")

        if order_type == "MARKET":
            result = place_market_order(symbol, side, quantity)
        else:
            result = place_limit_order(symbol, side, quantity, price)

        print("\nOrder Response:")
        print(f"Order ID: {result['orderId']}")
        print(f"Status: {result['status']}")
        print(f"Executed Qty: {result['executedQty']}")
        print(f"Avg Price: {result['avgPrice']}")

        print("\nOrder placed successfully!")

    except Exception as e:
        print(f"\nError: {str(e)}")


if __name__ == "__main__":
    app()
