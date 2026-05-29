# Sprint 6. Автотесты для Яндекс.Самоката

Проект содержит UI-автотесты для учебного сервиса
[Яндекс.Самокат](https://qa-scooter.praktikum-services.ru/) на Python,
pytest, Selenium WebDriver, Firefox и Allure.

## Стек

- Python 3
- pytest
- Selenium WebDriver
- Firefox
- Allure
- Page Object Model

## Структура

```text
Sprint_6/
├── pages/                  # Page Object классы
├── locators/               # Локаторы страниц
├── tests/                  # Автотесты
├── data.py                 # Тестовые данные
├── urls.py                 # URL сервиса
├── conftest.py             # pytest fixtures
├── requirements.txt        # Зависимости
├── pytest.ini              # Настройки pytest
└── allure_results/         # Результаты Allure
```

## Установка

```bash
pip install -r requirements.txt
```

Для запуска нужен установленный Firefox. Selenium Manager автоматически подберёт
драйвер для браузера.

Если Firefox установлен нестандартно, путь к бинарнику можно передать через
переменную окружения:

```bash
FIREFOX_BINARY=/path/to/firefox pytest tests --alluredir=allure_results
```

## Запуск тестов

```bash
pytest tests --alluredir=allure_results
```

Если нужно запустить браузер в headless-режиме:

```bash
HEADLESS=true pytest tests --alluredir=allure_results
```

## Allure-отчёт

```bash
allure serve allure_results
```

## Покрытие

- FAQ: раскрытие вопросов и проверка текстов ответов.
- Заказ самоката: позитивный сценарий через верхнюю и нижнюю кнопки заказа.
- Логотипы: переход по логотипу Самоката и открытие Дзена по логотипу Яндекса.
