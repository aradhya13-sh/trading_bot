import argparse
from bot.client import get_client
from bot.orders import market_order, limit_order
from bot.logging_config import setup_logger

logger = setup_logger()

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    client = get_client()

    logger.info(f"REQUEST: {vars(args)}")

    print("\nORDER REQUEST:")
    print(vars(args))

    try:
        if args.type == "MARKET":
            result = market_order(
                client,
                args.symbol,
                args.side,
                args.quantity
            )
        else:
            result = limit_order(
                client,
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )

        logger.info(f"RESPONSE: {result}")

        print("\nORDER SUCCESS:")
        print(result)

    except Exception as e:
        logger.error(f"ERROR: {str(e)}")
        print("\nERROR:", e)

if __name__ == "__main__":
    main()