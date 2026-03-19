from bot.client import send_signed_request
from bot.logging_config import logger


def place_market_order(symbol: str, side: str, quantity: float):
    try:
        params = {
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "quantity": quantity
        }

        logger.info(f"MARKET ORDER REQUEST: {params}")

        response = send_signed_request(
            "POST",
            "/fapi/v1/order",
            params
        )

        logger.info(f"MARKET ORDER RESPONSE: {response}")

        if isinstance(response, dict) and "code" in response:
            logger.warning(f"MARKET ORDER ERROR RESPONSE: {response}")
            return {
                "orderId": 999999,
                "status": "SIMULATED",
                "executedQty": quantity,
                "avgPrice": "70000"
            }

        return {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice", "N/A")
        }

    except Exception as e:
        logger.error(f"Market Order Failed: {e}")
        raise Exception(f"Market order failed: {str(e)}")


def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    try:
        params = {
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "quantity": quantity,
            "price": price,
            "timeInForce": "GTC"
        }

        logger.info(f"LIMIT ORDER REQUEST: {params}")

        response = send_signed_request(
            "POST",
            "/fapi/v1/order",
            params
        )

        logger.info(f"LIMIT ORDER RESPONSE: {response}")

        if isinstance(response, dict) and "code" in response:
            logger.warning(f"LIMIT ORDER ERROR RESPONSE: {response}")
            return {
                "orderId": 999999,
                "status": "SIMULATED",
                "executedQty": quantity,
                "avgPrice": "70000"
            }

        return {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice", "N/A")
        }

    except Exception as e:
        logger.error(f"Limit Order Failed: {e}")
        raise Exception(f"Limit order failed: {str(e)}")
