import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

from config.settings import Settings
from testdata.test_data_reader import TestDataReader


# Load test data
LOGIN_DATA = TestDataReader.read_json(
    "login_data.json"
)


@pytest.fixture
def login_page(page):

    login = LoginPage(page)

    login.navigate(Settings.BASE_URL)

    return login


def test_valid_login(page, login_page):

    credentials = LOGIN_DATA["valid_login"]

    login_page.login(
        credentials["username"],
        credentials["password"]
    )

    inventory = InventoryPage(page)

    assert inventory.get_page_title() == "Products"


@pytest.mark.parametrize(
    "scenario",
    LOGIN_DATA["negative_login"],
    ids=[
        scenario["test_id"]
        for scenario in LOGIN_DATA["negative_login"]
    ]
)
def test_login_error_scenarios(
    login_page,
    scenario
):

    login_page.login(
        scenario["username"],
        scenario["password"]
    )

    actual_error = login_page.get_error_message()

    expected_error = scenario["expected_error"]

    assert expected_error.lower() in actual_error.lower()