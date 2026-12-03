# UI-автотесты SauceDemo

UI-регрессия демонстрационного магазина [SauceDemo](https://www.saucedemo.com/) на Python, Playwright и pytest. Репозиторий включает автоматизированные сценарии и [отчёт об исследовательском тестировании](docs/bug-hunt-saucedemo.md) каталога и корзины.

## Покрытие

| Область | Проверки |
| --- | --- |
| Авторизация | Успешный вход, неверный пароль, заблокированная учётная запись. |
| Корзина | Изменение счётчика при добавлении и удалении товара. |
| Оформление заказа | От добавления товара в корзину до страницы подтверждения. |

Набор запускается в Chromium в headless-режиме. Используются демонстрационные учётные записи из [config/settings.py](config/settings.py). Адрес можно переопределить через `BASE_URL` для совместимого стенда. Проверки работы платёжных систем и других браузеров в набор не входят.

## Локальный запуск

Рекомендуется Python 3.12, как в CI. Из корня репозитория в виртуальном окружении выполните следующие команды.

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest tests --alluredir=allure-results
```

С установленным Allure CLI откройте отчёт командой `allure serve allure-results`.

## Как устроены тесты

- [pages](pages) — Page Object для входа, каталога, корзины и оформления заказа.
- [tests/conftest.py](tests/conftest.py) — новый браузерный контекст для каждого теста, фикстура авторизации и скриншот в Allure при падении на этапе выполнения теста.
- [GitHub Actions](https://github.com/ParamonovMO/qa-playwright-framework/actions/workflows/tests.yml) — прогоны при push в `main`, pull request и по ручному запуску. Отчёт доступен в артефакте `allure-report`.
