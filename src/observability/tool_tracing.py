from functools import wraps

from src.config.config import (
    load_config
)

from src.observability.logger import (
    get_logger
)

logger = get_logger(__name__)

config = load_config()


def trace_tool(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        if config["tracing"]["enabled"]:

            logger.info(
                f"Tool Called: "
                f"{func.__name__}"
            )

            if (
                    config["tracing"]
                    ["log_tool_args"]
            ):

                logger.info(
                    f"Args: "
                    f"{kwargs}"
                )

        result = func(
            *args,
            **kwargs
        )

        if (
                config["tracing"]["enabled"]
                and
                config["tracing"]
                ["log_tool_results"]
        ):

            logger.info(
                f"Result: "
                f"{result}"
            )

        logger.info(
            f"Tool Completed: "
            f"{func.__name__}"
        )

        return result

    return wrapper