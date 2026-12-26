"""Page objects for SDMNC home, contact and career pages."""
from selenium.webdriver.common.by import By
from .base_page import BasePage


class HomePage(BasePage):
    HEADING = (By.XPATH, "//*[contains(normalize-space(.), 'SDMNC - A Global Technology Company')]")
    CONTACT_LINK = (By.LINK_TEXT, "Contact us")
    IMAGES = (By.TAG_NAME, "img")
    LINKS = (By.TAG_NAME, "a")

    def heading_text(self):
        return self.visible(self.HEADING).text

    def go_to_contact(self):
        self.clickable(self.CONTACT_LINK).click()
        return ContactPage(self.driver)

    def image_count(self):
        return len(self.driver.find_elements(*self.IMAGES))

    def broken_images(self):
        """Images that finished loading but have zero natural width."""
        broken = []
        for img in self.driver.find_elements(*self.IMAGES):
            complete = self.driver.execute_script(
                "return arguments[0].complete && arguments[0].naturalWidth === 0", img)
            if complete:
                broken.append(img.get_attribute("src"))
        return broken

    def internal_links(self):
        hrefs = [a.get_attribute("href") for a in self.driver.find_elements(*self.LINKS)]
        return [h for h in hrefs if h and "sdmncsoftware.com" in h]


class ContactPage(BasePage):
    PATH = "/contactus"
    EMAIL = (By.XPATH, "//*[contains(., 'admin@sdmncsoftware.com')]")
    FORM_FIELDS = (By.CSS_SELECTOR, "form input, form textarea, form select")

    def open_page(self):
        return self.open(self.PATH)

    def form_field_count(self):
        return len(self.driver.find_elements(*self.FORM_FIELDS))


class CareerPage(BasePage):
    PATH = "/career"
    APPLY_LINKS = (By.LINK_TEXT, "Apply Now")

    def open_page(self):
        return self.open(self.PATH)

    def apply_link_count(self):
        return len(self.driver.find_elements(*self.APPLY_LINKS))
