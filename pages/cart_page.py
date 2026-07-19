from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    URL_FRAGMENT = "cart.html"
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[id^='remove']")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_item_count(self):
        return len(self.find_all(self.CART_ITEMS))

    def get_item_names(self):
        return [el.text for el in self.find_all(self.ITEM_NAMES)]

    def remove_item_by_index(self, index):
        buttons = self.find_all(self.REMOVE_BUTTONS)
        buttons[index].click()

    def go_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    def wait_until_loaded(self):
        self.wait.until(lambda d: self.URL_FRAGMENT in d.current_url)
        return self
