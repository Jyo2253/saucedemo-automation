import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.fixture
def logged_in_inventory(driver):
    LoginPage(driver).load().login("standard_user", "secret_sauce")
    return InventoryPage(driver)


def test_sort_price_low_to_high(logged_in_inventory):
    logged_in_inventory.sort_by("lohi")
    prices = logged_in_inventory.get_product_prices()
    assert prices == sorted(prices)


def test_sort_name_z_to_a(logged_in_inventory):
    logged_in_inventory.sort_by("za")
    names = logged_in_inventory.get_product_names()
    assert names == sorted(names, reverse=True)


def test_add_single_item_updates_cart_badge(logged_in_inventory):
    logged_in_inventory.add_item_to_cart_by_index(0)
    assert logged_in_inventory.get_cart_count() == 1


def test_add_multiple_items_updates_cart_badge(logged_in_inventory):
    logged_in_inventory.add_item_to_cart_by_index(0)
    logged_in_inventory.add_item_to_cart_by_index(1)
    logged_in_inventory.add_item_to_cart_by_index(2)
    assert logged_in_inventory.get_cart_count() == 3


def test_remove_item_from_cart(logged_in_inventory):
    logged_in_inventory.add_item_to_cart_by_index(0)
    logged_in_inventory.add_item_to_cart_by_index(1)
    logged_in_inventory.go_to_cart()

    cart_page = CartPage(logged_in_inventory.driver)
    assert cart_page.get_item_count() == 2

    cart_page.remove_item_by_index(0)
    assert cart_page.get_item_count() == 1
