import argparse

from bot.orders import (
    place_market_order,
    place_limit_order
)

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)

from bot.logging_config import (
    setup_logger
)

logger = setup_logger()


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True
    )

    parser.add_argument(
        "--side",
        required=True
    )

    parser.add_argument(
        "--type",
        required=True
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float
    )

    parser.add_argument(
        "--price",
        type=float
    )

    args = parser.parse_args()

    try:

        side = validate_side(
            args.side
        )

        order_type = validate_order_type(
            args.type
        )

        quantity = validate_quantity(
            args.quantity
        )

        logger.info(
            f"REQUEST: {vars(args)}"
        )

        print("\nORDER REQUEST")
        print(vars(args))

        if order_type == "MARKET":

            response = place_market_order(
                args.symbol,
                side,
                quantity
            )

        else:

            if args.price is None:
                raise ValueError(
                    "LIMIT requires price"
                )

            response = place_limit_order(
                args.symbol,
                side,
                quantity,
                args.price
            )

        logger.info(
            f"RESPONSE: {response}"
        )

        print("\nSUCCESS")
        print(
            "Order ID:",
            response.get("orderId")
        )

        print(
            "Status:",
            response.get("status")
        )

        print(
            "Executed Qty:",
            response.get("executedQty")
        )

        print(
            "Avg Price:",
            response.get("avgPrice")
        )

    except Exception as e:

        logger.error(str(e))

        print(
            "\nFAILED:",
            e
        )


if __name__ == "__main__":
    main()