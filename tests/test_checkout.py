from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout_with_valid_information(inventory_page):

    # Add product
    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    # Open cart
    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    # Proceed to checkout
    cart.proceed_to_checkout()

    checkout = CheckoutPage(inventory_page.page)

    # Enter customer information
    checkout.enter_customer_information(
        first_name="John",
        last_name="Smith",
        postal_code="12345"
    )

    # Continue
    checkout.continue_checkout()

    # Verify overview
    assert checkout.get_page_title() == "Checkout: Overview"

    assert checkout.get_checkout_item_count() == 1

    assert checkout.get_subtotal() == "Item total: $29.99"

    # Finish order
    checkout.finish_order()

    # Verify order confirmation
    assert checkout.get_confirmation_message() == (
        "Thank you for your order!"
    )


def test_checkout_without_first_name(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    cart.proceed_to_checkout()

    checkout = CheckoutPage(inventory_page.page)

    checkout.enter_customer_information(
        first_name="",
        last_name="Smith",
        postal_code="12345"
    )

    checkout.continue_checkout()

    assert "First Name is required" in (
        checkout.get_error_message()
    )


def test_checkout_without_last_name(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    cart.proceed_to_checkout()

    checkout = CheckoutPage(inventory_page.page)

    checkout.enter_customer_information(
        first_name="John",
        last_name="",
        postal_code="12345"
    )

    checkout.continue_checkout()

    assert "Last Name is required" in (
        checkout.get_error_message()
    )


def test_checkout_without_postal_code(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    cart.proceed_to_checkout()

    checkout = CheckoutPage(inventory_page.page)

    checkout.enter_customer_information(
        first_name="John",
        last_name="Smith",
        postal_code=""
    )

    checkout.continue_checkout()

    assert "Postal Code is required" in (
        checkout.get_error_message()
    )