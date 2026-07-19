"""Base page object — shared waits and helpers used by every page class."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import os
import time


class BasePage:
    DEFAULT_TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.DEFAULT_TIMEOUT)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        time.sleep(0.3)  # let scroll/transition animation settle
        try:
            el.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", el)
        time.sleep(0.3)  # let post-click navigation/render begin

    def type_text(self, locator, text):
        el = self.find(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text

    def is_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def select_dropdown_by_value(self, locator, value):
        from selenium.webdriver.support.ui import Select
        Select(self.find(locator)).select_by_value(value)

    def capture_failure_screenshot(self, test_name):
        os.makedirs("reports/screenshots", exist_ok=True)
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        filename = f"reports/screenshots/fail_{test_name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        return filename