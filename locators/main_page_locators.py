from selenium.webdriver.common.by import By


class MainPageLocators:
    TOP_ORDER_BUTTON = (By.XPATH, ".//button[text()='Заказать']")
    BOTTOM_ORDER_BUTTON = (
        By.XPATH,
        ".//div[contains(@class, 'Home_FinishButton')]//button",
    )

    FAQ_SECTION = (By.CLASS_NAME, "accordion")
    FAQ_QUESTION = ".//div[@id='accordion__heading-{}']"
    FAQ_ANSWER = ".//div[@id='accordion__panel-{}']/p"

    SCOOTER_LOGO = (By.XPATH, ".//a[contains(@class, 'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, ".//a[contains(@class, 'Header_LogoYandex')]")
    COOKIE_ACCEPT_BUTTON = (By.XPATH, ".//button[text()='да все привыкли']")
