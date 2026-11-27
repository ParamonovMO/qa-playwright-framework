"""Страница авторизации."""
import allure
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)

    @allure.step("Открыть страницу логина")
    def open(self) -> None:
        self.goto("/")
        expect(self.page.locator(self.LOGIN_BUTTON)).to_be_visible()

    @allure.step("Войти как «{username}»")
    def login(self, username: str, password: str) -> None:
        self.page.fill(self.USERNAME_INPUT, username)
        self.page.fill(self.PASSWORD_INPUT, password)
        self.page.click(self.LOGIN_BUTTON)

    @allure.step("Получить текст ошибки авторизации")
    def error_message(self) -> str:
        return self.page.locator(self.ERROR_MESSAGE).inner_text()
