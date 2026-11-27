"""Сценарии авторизации."""
import allure
import pytest

from config.settings import LOCKED_USER, STANDARD_PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@allure.feature("Авторизация")
class TestLogin:
    @allure.title("Успешный вход стандартным пользователем")
    def test_successful_login(self, page):
        login = LoginPage(page)
        login.open()
        login.login(STANDARD_USER, STANDARD_PASSWORD)
        InventoryPage(page).expect_visible()

    @allure.title("Неверный пароль — показывается сообщение об ошибке")
    def test_invalid_password_shows_error(self, page):
        login = LoginPage(page)
        login.open()
        login.login(STANDARD_USER, "wrong_password")
        error = login.error_message()
        assert "Username and password do not match" in error

    @allure.title("Заблокированный пользователь — ошибка блокировки")
    def test_locked_out_user(self, page):
        login = LoginPage(page)
        login.open()
        login.login(LOCKED_USER, STANDARD_PASSWORD)
        error = login.error_message()
        assert "locked out" in error
