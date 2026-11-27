"""Общие фикстуры: браузер, страница, авторизованный пользователь.

Скриншот провалившегося теста автоматически прикрепляется к Allure-отчёту.
"""
import allure
import pytest
from playwright.sync_api import Page, sync_playwright

from config.settings import STANDARD_PASSWORD, STANDARD_USER
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def page() -> Page:
    """Свежая страница браузера на каждый тест."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()
        yield page
        context.close()
        browser.close()


@pytest.fixture
def authorized_page(page: Page) -> InventoryPage:
    """Пользователь, уже залогиненный в каталог товаров."""
    login = LoginPage(page)
    login.open()
    login.login(STANDARD_USER, STANDARD_PASSWORD)
    inventory = InventoryPage(page)
    inventory.expect_visible()
    return inventory


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page is not None:
            try:
                allure.attach(
                    page.screenshot(full_page=True),
                    name=f"{item.name}-failure-screenshot",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception:
                pass
