from pages.cart_page import CartPage


def test_cart_page_displayed(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    assert cart.get_page_title() == "Your Cart"


def test_cart_contains_added_product(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    product_names = cart.get_cart_product_names()

    assert "Sauce Labs Backpack" in product_names


def test_remove_product_from_cart(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    cart.remove_product(
        "sauce-labs-backpack"
    )

    assert cart.get_cart_item_count() == 0


def test_continue_shopping(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    cart.continue_shopping()

    assert inventory_page.get_page_title() == "Products"


def test_proceed_to_checkout(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)

    cart.proceed_to_checkout()

    from pages.checkout_page import CheckoutPage

    checkout = CheckoutPage(inventory_page.page)

    assert checkout.get_page_title() == "Checkout: Your Information"