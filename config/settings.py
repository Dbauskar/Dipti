import os
from pathlib import Path

from dotenv import load_dotenv


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")


def get_boolean(name, default):

    value = os.getenv(name, default).strip().lower()

    if value in ("true", "1", "yes", "on"):
        return True

    if value in ("false", "0", "no", "off"):
        return False

    raise ValueError(
        f"Invalid boolean value for {name}: {value}"
    )


class Settings:

    BASE_URL = os.getenv(
        "BASE_URL",
        "https://www.saucedemo.com/"
    )

    BROWSER = os.getenv(
        "BROWSER",
        "chromium"
    ).strip().lower()

    HEADLESS = get_boolean(
        "HEADLESS",
        "true"
    )

    TIMEOUT = int(
        os.getenv("TIMEOUT", "30000")
    )