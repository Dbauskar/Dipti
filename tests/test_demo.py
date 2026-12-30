from playwright.sync_api import (
    TimeoutError as PlaywrightTimeoutError
)

from core.logger import get_logger


logger = get_logger(__name__)


def test_handle_missing_button(page):

    page.set_content("""
        <html>
            <body>
                <h1>Login Page</h1>
            </body>
        </html>
    """)

    try:

        page.get_by_role(
            "button",
            name="Submit"
        ).click(timeout=2000)

    except PlaywrightTimeoutError:

        logger.warning(
            "Submit button was not found. "
            "Expected timeout handled successfully."
        )

    else:

        raise AssertionError(
            "Submit button unexpectedly existed"
        )