from playwright.sync_api import Page, Locator

from pages.base_page import BasePage
from core.logger import get_logger


logger = get_logger(__name__)


class CartPage(BasePage):

    def __init__(self, page: Page):

        super().__init__(page)

        # Locators
        self.page_title: Locator = page.locator(".title")

        self.cart_items: Locator = page.locator(
            ".cart_item"
        )

        self.product_names: Locator = page.locator(
            ".cart_item .inventory_item_name"
        )

        self.checkout_button: Locator = page.locator(
            "#checkout"
        )

        self.continue_shopping_button: Locator = page.locator(
            "#continue-shopping"
        )

    # Get cart page title
    def get_page_title(self):

        return self.get_text(self.page_title)

    # Get number of products in cart
    def get_cart_item_count(self):

        return self.cart_items.count()

    # Get products in cart
    def get_cart_product_names(self):

        return self.product_names.all_text_contents()

    # Remove product from cart
    def remove_product(self, product_id):

        logger.info("Removing product from cart: %s", product_id)

        remove_button = self.page.locator(
            f"#remove-{product_id}"
        )

        self.click(remove_button)

    # Continue shopping
    def continue_shopping(self):

        logger.info("Continuing shopping")

        self.click(self.continue_shopping_button)

    # Proceed to checkout
    def proceed_to_checkout(self):

        logger.info("Proceeding to checkout")

        self.click(self.checkout_button)