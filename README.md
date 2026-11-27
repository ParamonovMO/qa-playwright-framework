# QA Playwright Framework

Автоматизированные UI-тесты на **Python + Playwright** с отчётами **Allure** и прогоном в **GitHub Actions**.

[![Tests](https://github.com/ParamonovMO/qa-playwright-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/ParamonovMO/qa-playwright-framework/actions/workflows/tests.yml)

## Стек

| Слой            | Технологии                                  |
|-----------------|---------------------------------------------|
| Автоматизация   | Python, Playwright, Pytest                  |
| Отчётность      | Allure (steps, attachments, скриншоты при падении) |
| Архитектура     | Page Object, фикстуры, параметризация        |
| CI              | GitHub Actions: прогон тестов → Allure-отчёт в артефактах |

## Запуск локально

```bash
pip install -r requirements.txt
playwright install chromium

pytest tests --alluredir=allure-results
allure serve allure-results
```

## Что покрывают тесты

- Авторизация: валидные и невалидные данные, заблокированный пользователь
- Корзина: добавление/удаление товаров, счётчик
- Полный сценарий покупки: каталог → корзина → оформление → подтверждение заказа

## Структура

```
├── config/settings.py      # URL приложения и тестовые пользователи
├── pages/                  # Page Object'ы (base, login, inventory, cart, checkout)
├── tests/                  # тесты и фикстуры (conftest.py)
└── .github/workflows/      # CI: прогон и Allure-отчёт
```
