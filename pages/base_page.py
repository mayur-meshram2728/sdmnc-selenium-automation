"""Base page object: shared waits and helpers."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    BASE_URL = "https://www.sdmncsoftware.com"

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path="/"):
        self.driver.get(self.BASE_URL + path)
        return self

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def body_text(self):
        return self.visible(("tag name", "body")).text

    def save_screenshot(self, name):
        self.driver.save_screenshot(f"screenshots/{name}.png")
