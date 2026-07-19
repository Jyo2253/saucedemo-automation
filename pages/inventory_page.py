from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    URL = "https://www.saucedemo.com/inventory.html"

    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def is_loaded(self):
        return "inventory.html" in self.driver.current_url

    def sort_by(self, value):
        # value examples: 'lohi' (price low-high), 'za' (name Z-A)
        self.select_dropdown_by_value(self.SORT_DROPDOWN, value)

    def get_product_names(self):
        return [el.text for el in self.find_all(self.PRODUCT_NAMES)]

    def get_product_prices(self):
        return [float(el.text.replace("$", "")) for el in self.find_all(self.PRODUCT_PRICES)]

    def add_item_to_cart_by_index(self, index):
        buttons = self.find_all(self.ADD_TO_CART_BUTTONS)
        buttons[index].click()

    def get_cart_count(self):
        if self.is_visible(self.CART_BADGE, timeout=2):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def go_to_cart(self):
        self.click(self.CART_LINK)
