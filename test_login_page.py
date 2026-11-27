"""Checks for the shop's login and registration forms."""

from .pages.login_page import LoginPage


def test_login_page_has_both_forms(browser):
    page = LoginPage(browser, "http://selenium1py.pythonanywhere.com/accounts/login/")
    page.open()
    page.should_be_login_page()
