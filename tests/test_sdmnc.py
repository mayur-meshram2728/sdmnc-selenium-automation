"""8 automated test cases for https://www.sdmncsoftware.com (Selenium + pytest).

Mapped to manual cases TC-01, TC-02, TC-07, TC-09, TC-13, TC-19, TC-27, TC-31.
Login tests are intentionally not automated: no public login page was found
during manual testing (see bug report BUG-08), so credentials cannot be used
until SDMNC confirms the login URL.
"""
import os
import requests
import pytest
from selenium.webdriver.common.by import By
from pages.home_page import HomePage, ContactPage, CareerPage


def test_tc01_homepage_title(driver):
    page = HomePage(driver).open("/")
    assert driver.title.strip(), "Homepage title is empty"
    assert "SDMNC" in page.body_text()


def test_tc02_homepage_main_heading(driver):
    page = HomePage(driver).open("/")
    assert "Global Technology Company" in page.heading_text()


def test_tc07_contact_navigation(driver):
    page = HomePage(driver).open("/")
    page.go_to_contact()
    assert "/contactus" in driver.current_url
    assert "admin@sdmncsoftware.com" in page.body_text()


def test_tc09_contact_form_present(driver):
    """Known defect BUG-01: form may be missing; test documents expected behaviour."""
    page = ContactPage(driver).open_page()
    assert page.form_field_count() > 0, "No contact form fields found (BUG-01)"


def test_tc13_career_apply_links(driver):
    page = CareerPage(driver).open_page()
    assert page.apply_link_count() >= 1
    assert "We're hiring" in page.body_text() or "hiring" in page.body_text().lower()


def test_tc19_footer_contact_details(driver):
    page = HomePage(driver).open("/")
    text = page.body_text()
    assert "+91 8421211059" in text
    assert "Kharadi" in text and "Pune - 411014" in text


def test_tc27_images_load(driver):
    page = HomePage(driver).open("/")
    assert page.image_count() > 0
    assert page.broken_images() == [], f"Broken images: {page.broken_images()}"


def test_tc31_internal_links_not_broken(driver):
    page = HomePage(driver).open("/")
    links = sorted(set(page.internal_links()))[:15]  # sample to keep run fast
    assert links, "No internal links found"
    failures = []
    for url in links:
        try:
            r = requests.head(url, timeout=10, allow_redirects=True)
            if r.status_code >= 400:
                failures.append((url, r.status_code))
        except requests.RequestException as exc:
            failures.append((url, str(exc)))
    assert failures == [], f"Broken internal links: {failures}"


@pytest.mark.skipif(not os.getenv("SDMNC_LOGIN_URL"),
                    reason="No public login page found (BUG-08); set SDMNC_LOGIN_URL when confirmed")
def test_login_placeholder(driver):
    driver.get(os.environ["SDMNC_LOGIN_URL"])
    assert driver.find_element(By.CSS_SELECTOR, "input[type='password']")
