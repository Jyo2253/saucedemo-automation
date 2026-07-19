import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutInfoPage, CheckoutReviewPage


@pytest.fixture
def cart_with_items(driver):
    LoginPage(driver).load().login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    inventory.add_item_to_cart_by_index(0)
    inventory.add_item_to_cart_by_index(1)
    inventory.go_to_cart()
    CartPage(driver).wait_until_loaded().go_to_checkout()
    return driver


def test_checkout_requires_first_name(cart_with_items):
    info_page = CheckoutInfoPage(cart_with_items)
    info_page.fill_info("", "Doe", "33431")
    info_page.continue_to_review()
    assert "first name is required" in info_page.get_error_text().lower()


def test_checkout_requires_postal_code(cart_with_items):
    info_page = CheckoutInfoPage(cart_with_items)
    info_page.fill_info("Jane", "Doe", "")
    info_page.continue_to_review()
    assert "postal code is required" in info_page.get_error_text().lower()


def test_checkout_totals_and_tax_calculation(cart_with_items):
    info_page = CheckoutInfoPage(cart_with_items)
    info_page.fill_info("Jane", "Doe", "33431")
    info_page.continue_to_review()

    review_page = CheckoutReviewPage(cart_with_items)
    item_total = review_page.get_item_total()
    tax = review_page.get_tax()
    total = review_page.get_total()

    # SauceDemo tax is a fixed rate; verify total = item_total + tax
    assert round(item_total + tax, 2) == round(total, 2)


def test_complete_checkout_reaches_confirmation(cart_with_items):
    info_page = CheckoutInfoPage(cart_with_items)
    info_page.fill_info("Jane", "Doe", "33431")
    info_page.continue_to_review()

    review_page = CheckoutReviewPage(cart_with_items)
    review_page.finish_order()

    assert review_page.get_confirmation_text() == "Thank you for your order!"
