import logging
from pathlib import Path

LOG_FILE = Path.cwd() / "agent.log"

logger = logging.getLogger("csv_agent")

if not logger.handlers:

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = logging.FileHandler(LOG_FILE)

    file_handler.setFormatter(
        formatter
    )

    logger.addHandler(
        file_handler
    )

def get_logger(name: str):
    return logger