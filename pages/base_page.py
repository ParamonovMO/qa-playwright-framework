"""Базовый класс всех Page Object'ов проекта."""
from playwright.sync_api import Page

from config.settings import BASE_URL


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def goto(self, path: str = "/") -> None:
        """Открыть страницу приложения по относительному пути."""
        self.page.goto(f"{BASE_URL}{path}")
