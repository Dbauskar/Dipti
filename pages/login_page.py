from playwright.sync_api import Page, Locator

from pages.base_page import BasePage
from core.logger import get_logger


logger = get_logger(__name__)


class LoginPage(BasePage):

    def __init__(self, page: Page):

        super().__init__(page)

        # Locators
        self.username: Locator = page.locator("#user-name")
        self.password: Locator = page.locator("#password")
        self.login_button: Locator = page.locator("#login-button")

        self.error_message: Locator = page.locator(
            "[data-test='error']"
        )

    # Page Actions
    def login(self, username, password):

        logger.info("Attempting to log in")

        self.enter_text(self.username, username)

        self.enter_text(self.password, password)

        self.click(self.login_button)

    # Get Error Message
    def get_error_message(self):

        logger.info("Retrieving error message")

        return self.get_text(self.error_message)