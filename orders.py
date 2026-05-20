from bot.logging_config import setup_logger

logger = setup_logger()

def execute_order(client, symbol, side, order_type, quantity, price=None):
    logger.info(
        f"Placing order | Symbol={symbol} Side={side} "
        f"Type={order_type} Quantity={quantity} Price={price}"
    )

    response = client.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

    logger.info(f"Order Response: {response}")
    return response
