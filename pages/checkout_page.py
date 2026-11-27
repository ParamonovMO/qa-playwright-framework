"""Оформление заказа: данные покупателя и подтверждение."""
import allure
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = "#first-name"
    LAST_NAME = "#last-name"
    POSTAL_CODE = "#postal-code"
    CONTINUE_BUTTON = "#continue"
    FINISH_BUTTON = "#finish"
    COMPLETE_HEADER = ".complete-header"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @allure.step("Заполнить данные покупателя: {first_name} {last_name}")
    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.page.fill(self.FIRST_NAME, first_name)
        self.page.fill(self.LAST_NAME, last_name)
        self.page.fill(self.POSTAL_CODE, postal_code)
        self.page.click(self.CONTINUE_BUTTON)

    @allure.step("Подтвердить заказ")
    def finish(self) -> None:
        self.page.locator(self.FINISH_BUTTON).click()

    @allure.step("Проверить успешное оформление заказа")
    def expect_order_complete(self) -> None:
        expect(self.page.locator(self.COMPLETE_HEADER)).to_have_text("Thank you for your order!")
