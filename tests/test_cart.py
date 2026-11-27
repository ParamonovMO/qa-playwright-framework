"""Работа с корзиной и оформление заказа."""
import allure

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


@allure.feature("Корзина")
class TestCart:
    @allure.title("Добавление товара увеличивает счётчик корзины")
    def test_add_to_cart_updates_badge(self, authorized_page):
        authorized_page.add_to_cart(BACKPACK)
        assert authorized_page.cart_badge_count() == 1

    @allure.title("Удаление товара сбрасывает счётчик корзины")
    def test_remove_from_cart_clears_badge(self, authorized_page):
        authorized_page.add_to_cart(BACKPACK)
        authorized_page.remove_from_cart(BACKPACK)
        assert authorized_page.cart_badge_count() == 0

    @allure.title("Полный сценарий: два товара в корзину, оформление, подтверждение заказа")
    def test_checkout_complete_flow(self, authorized_page):
        authorized_page.add_to_cart(BACKPACK)
        authorized_page.add_to_cart(BIKE_LIGHT)

        cart = authorized_page.open_cart()
        cart.expect_items_count(2)

        checkout = cart.start_checkout()
        checkout.fill_customer_info("Maxim", "Paramonov", "614000")
        checkout.finish()
        checkout.expect_order_complete()
