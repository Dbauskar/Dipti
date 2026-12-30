import pytest

from pages.login_page import LoginPage
from config.settings import Settings

from testdata.test_data_reader import TestDataReader


LOGIN_DATA = TestDataReader.read_excel(
    "login_data.xlsx",
    "NegativeLogin"
)


@pytest.fixture
def login_page(page):

    login = LoginPage(page)

    login.navigate(Settings.BASE_URL)

    return login


@pytest.mark.parametrize(
    "scenario",
    LOGIN_DATA,
    ids=[
        scenario["test_id"]
        for scenario in LOGIN_DATA
    ]
)
def test_login_using_excel(
    login_page,
    scenario
):

    login_page.login(
        str(scenario["username"]),
        str(scenario["password"])
    )

    actual_error = login_page.get_error_message()

    expected_error = str(
        scenario["expected_error"]
    )

    assert expected_error.lower() in actual_error.lower()