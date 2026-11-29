"""Page object for the shopping basket."""

from .base_page import BasePage
from .locators import BasketPageLocators as Locators


class BasketPage(BasePage):
    def should_not_be_products_in_basket(self):
        assert self.is_not_element_present(*Locators.BASKET_ITEMS), (
            "Products are present in a basket that should be empty"
        )

    def should_be_empty_basket_message(self):
        assert self.is_element_present(*Locators.BASKET_EMPTY_MESSAGE), (
            "Empty basket message is missing"
        )
        message = self.browser.find_element(*Locators.BASKET_EMPTY_MESSAGE).text.lower()
        assert "basket is empty" in message, f"Unexpected basket message: {message!r}"
