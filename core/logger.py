import logging
import os
from pathlib import Path


LOG_DIR = Path(__file__).resolve().parent.parent / "logs"

LOG_DIR.mkdir(
    parents=True,
    exist_ok=True
)

# Identify the Pytest worker
WORKER_ID = os.getenv("PYTEST_XDIST_WORKER")

# Create separate log files for parallel workers
if WORKER_ID:

    LOG_FILE = LOG_DIR / f"automation-{WORKER_ID}.log"

else:

    LOG_FILE = LOG_DIR / "automation.log"


def get_logger(name):

    logger = logging.getLogger(name)

    logger.setLevel(logging.INFO)

    logger.propagate = False

    if not logger.handlers:

        file_handler = logging.FileHandler(
            LOG_FILE,
            encoding="utf-8"
        )

        console_handler = logging.StreamHandler()

        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - "
            "%(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger