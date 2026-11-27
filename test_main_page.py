"""Smoke test for navigation from the shop home page to login."""

from selenium.webdriver.common.by import By


def test_guest_can_go_to_login_page(browser):
    browser.get("http://selenium1py.pythonanywhere.com/")
    browser.find_element(By.CSS_SELECTOR, "#login_link").click()
    assert "login" in browser.current_url
