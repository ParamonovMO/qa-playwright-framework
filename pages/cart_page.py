"""Корзина покупателя."""
import allure
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = ".cart_item"
    CHECKOUT_BUTTON = "#checkout"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @allure.step("Проверить, что в корзине {expected_count} товар(а/ов)")
    def expect_items_count(self, expected_count: int) -> None:
        expect(self.page.locator(self.CART_ITEMS)).to_have_count(expected_count)

    @allure.step("Перейти к оформлению заказа")
    def start_checkout(self) -> "CheckoutPage":
        self.page.locator(self.CHECKOUT_BUTTON).click()
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.page)
