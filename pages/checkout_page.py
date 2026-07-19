from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutInfoPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def fill_info(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)

    def continue_to_review(self):
        self.click(self.CONTINUE_BUTTON)

    def get_error_text(self):
        return self.get_text(self.ERROR_MESSAGE)


class CheckoutReviewPage(BasePage):
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def get_item_total(self):
        return float(self.get_text(self.ITEM_TOTAL).replace("Item total: $", ""))

    def get_tax(self):
        return float(self.get_text(self.TAX).replace("Tax: $", ""))

    def get_total(self):
        return float(self.get_text(self.TOTAL).replace("Total: $", ""))

    def finish_order(self):
        self.click(self.FINISH_BUTTON)

    def get_confirmation_text(self):
        return self.get_text(self.COMPLETE_HEADER)
