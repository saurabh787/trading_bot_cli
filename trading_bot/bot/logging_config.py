from loguru import logger
import os

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "trading.log")

if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

logger.add(
    LOG_FILE,
    rotation="1 MB",
    level="INFO",
    format="{time} | {level} | {message}"
)
