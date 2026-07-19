import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

VALID_PASSWORD = "secret_sauce"


def test_standard_user_login_succeeds(driver):
    login_page = LoginPage(driver).load()
    login_page.login("standard_user", VALID_PASSWORD)

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()


def test_locked_out_user_is_blocked(driver):
    login_page = LoginPage(driver).load()
    login_page.login("locked_out_user", VALID_PASSWORD)

    assert login_page.is_on_login_page()
    assert "locked out" in login_page.get_error_text().lower()


@pytest.mark.parametrize("username,password,expected_fragment", [
    ("", "", "username is required"),
    ("standard_user", "", "password is required"),
    ("", VALID_PASSWORD, "username is required"),
    ("standard_user", "wrong_password", "do not match"),
])
def test_invalid_credentials_show_error(driver, username, password, expected_fragment):
    login_page = LoginPage(driver).load()
    login_page.login(username, password)

    assert login_page.is_on_login_page()
    assert expected_fragment in login_page.get_error_text().lower()
