from playwright.sync_api import Page, Locator

from pages.base_page import BasePage
from core.logger import get_logger


logger = get_logger(__name__)


class CheckoutPage(BasePage):

    def __init__(self, page: Page):

        super().__init__(page)

        # Checkout Information Locators
        self.first_name: Locator = page.locator("#first-name")

        self.last_name: Locator = page.locator("#last-name")

        self.postal_code: Locator = page.locator("#postal-code")

        self.continue_button: Locator = page.locator("#continue")

        self.cancel_button: Locator = page.locator("#cancel")

        # Checkout Overview Locators
        self.finish_button: Locator = page.locator("#finish")

        self.summary_items: Locator = page.locator(
            ".cart_item"
        )

        self.subtotal: Locator = page.locator(
            ".summary_subtotal_label"
        )

        self.tax: Locator = page.locator(
            ".summary_tax_label"
        )

        self.total: Locator = page.locator(
            ".summary_total_label"
        )

        # Error Message
        self.error_message: Locator = page.locator(
            "[data-test='error']"
        )

        # Order Confirmation
        self.confirmation_message: Locator = page.locator(
            ".complete-header"
        )

        self.back_home_button: Locator = page.locator(
            "#back-to-products"
        )

        self.page_title: Locator = page.locator(".title")

    # Enter customer information
    def enter_customer_information(
        self,
        first_name,
        last_name,
        postal_code
    ):

        logger.info("Entering checkout information")

        self.enter_text(self.first_name, first_name)

        self.enter_text(self.last_name, last_name)

        self.enter_text(self.postal_code, postal_code)

    # Continue to checkout overview
    def continue_checkout(self):

        logger.info("Continuing to checkout overview")

        self.click(self.continue_button)

    # Get checkout error message
    def get_error_message(self):

        logger.info("Retrieving checkout error message")

        return self.get_text(self.error_message)

    # Get checkout page title
    def get_page_title(self):

        return self.get_text(self.page_title)

    # Get products in checkout overview
    def get_checkout_item_count(self):

        return self.summary_items.count()

    # Get subtotal
    def get_subtotal(self):

        return self.get_text(self.subtotal)

    # Get tax
    def get_tax(self):

        return self.get_text(self.tax)

    # Get total
    def get_total(self):

        return self.get_text(self.total)

    # Finish order
    def finish_order(self):

        logger.info("Completing order")

        self.click(self.finish_button)

    # Get confirmation message
    def get_confirmation_message(self):

        logger.info("Retrieving order confirmation")

        return self.get_text(self.confirmation_message)

    # Return to inventory page
    def back_to_products(self):

        self.click(self.back_home_button)