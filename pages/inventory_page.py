from playwright.sync_api import Page, Locator

from pages.base_page import BasePage
from core.logger import get_logger


logger = get_logger(__name__)


class InventoryPage(BasePage):

    def __init__(self, page: Page):

        super().__init__(page)

        # Locators
        self.page_title: Locator = page.locator(".title")

        self.inventory_items: Locator = page.locator(
            ".inventory_item"
        )

        self.product_names: Locator = page.locator(
            ".inventory_item_name"
        )

        self.shopping_cart: Locator = page.locator(
            ".shopping_cart_link"
        )

        self.cart_badge: Locator = page.locator(
            ".shopping_cart_badge"
        )

    # Get inventory page title
    def get_page_title(self):

        return self.get_text(self.page_title)

    # Get total number of products
    def get_product_count(self):

        return self.inventory_items.count()

    # Get all product names
    def get_product_names(self):

        return self.product_names.all_text_contents()

    # Add product to cart
    def add_product_to_cart(self, product_id):

        logger.info("Adding product to cart: %s", product_id)

        add_button = self.page.locator(
            f"#add-to-cart-{product_id}"
        )

        self.click(add_button)

    # Remove product from cart
    def remove_product_from_cart(self, product_id):

        logger.info("Removing product from cart: %s", product_id)

        remove_button = self.page.locator(
            f"#remove-{product_id}"
        )

        self.click(remove_button)

    # Get cart badge count
    def get_cart_badge_count(self):

        if self.cart_badge.count() == 0:
            return 0

        return int(self.get_text(self.cart_badge))

    # Open shopping cart
    def open_cart(self):

        logger.info("Opening shopping cart")

        self.click(self.shopping_cart)