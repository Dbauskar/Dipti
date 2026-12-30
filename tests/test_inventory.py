def test_inventory_page_displayed(inventory_page):
    
    assert inventory_page.get_page_title() == "Products"


def test_inventory_products_displayed(inventory_page):

    assert inventory_page.get_product_count() > 0


def test_inventory_product_names(inventory_page):

    product_names = inventory_page.get_product_names()

    assert "Sauce Labs Backpack" in product_names


def test_add_product_to_cart(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    assert inventory_page.get_cart_badge_count() == 1


def test_add_multiple_products(inventory_page):

    inventory_page.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory_page.add_product_to_cart(
        "sauce-labs-bike-light"
    )

    assert inventory_page.get_cart_badge_count() == 2