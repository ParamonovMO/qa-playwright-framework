"""Каталог товаров."""
import allure
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class InventoryPage(BasePage):
    ITEMS = ".inventory_item"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @allure.step("Открыть каталог товаров")
    def open(self) -> None:
        self.goto("/inventory.html")
        expect(self.page.locator(self.ITEMS).first).to_be_visible()

    @allure.step("Проверить, что каталог открыт")
    def expect_visible(self) -> None:
        expect(self.page.locator(self.ITEMS).first).to_be_visible()

    @staticmethod
    def _test_id(product_name: str, action: str) -> str:
        """'Sauce Labs Backpack' -> 'add-to-cart-sauce-labs-backpack'."""
        slug = product_name.lower().replace(" ", "-")
        return f"[data-test='{action}-{slug}']"

    @allure.step("Добавить «{product_name}» в корзину")
    def add_to_cart(self, product_name: str) -> None:
        self.page.locator(self._test_id(product_name, "add-to-cart")).click()

    @allure.step("Удалить «{product_name}» из корзины")
    def remove_from_cart(self, product_name: str) -> None:
        self.page.locator(self._test_id(product_name, "remove")).click()

    @allure.step("Получить счётчик товаров в корзине")
    def cart_badge_count(self) -> int:
        """После удаления последнего товара бейдж скрывается сайтом — считаем это нулём."""
        badge = self.page.locator(self.CART_BADGE)
        if badge.count() == 0:
            return 0
        return int(badge.inner_text())

    @allure.step("Открыть корзину")
    def open_cart(self) -> "CartPage":
        self.page.locator(self.CART_LINK).click()
        from pages.cart_page import CartPage
        return CartPage(self.page)
