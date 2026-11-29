"""Page object for the shop product page."""

from .base_page import BasePage
from .locators import ProductPageLocators as Locators


class ProductPage(BasePage):
    def add_to_basket(self):
        self.browser.find_element(*Locators.ADD_TO_BASKET).click()

    def get_product_name(self):
        return self.browser.find_element(*Locators.PRODUCT_NAME).text

    def get_product_price(self):
        return self.browser.find_element(*Locators.PRODUCT_PRICE).text

    def should_be_product_added(self, product_name):
        displayed_name = self.browser.find_element(*Locators.ADDED_PRODUCT_NAME).text
        assert displayed_name == product_name, (
            f"Added product name {displayed_name!r} differs from {product_name!r}"
        )

    def should_be_correct_basket_total(self, product_price):
        displayed_price = self.browser.find_element(*Locators.BASKET_TOTAL_PRICE).text
        assert displayed_price == product_price, (
            f"Basket total {displayed_price!r} differs from {product_price!r}"
        )

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*Locators.SUCCESS_MESSAGE), (
            "Success message is presented, but should not be"
        )

    def should_disappear_success_message(self):
        assert self.is_disappeared(*Locators.SUCCESS_MESSAGE), (
            "Success message did not disappear"
        )
