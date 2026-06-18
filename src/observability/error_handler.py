from functools import wraps

from src.observability.logger import (
    get_logger
)

logger = get_logger(__name__)


def handle_tool_errors(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        try:

            return func(
                *args,
                **kwargs
            )

        except Exception:

            logger.exception(
                f"Tool Failed: "
                f"{func.__name__}"
            )

            raise

    return wrapper