from selenium.webdriver.common.by import By


class OrderPageLocators:
    NAME_INPUT = (By.XPATH, ".//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, ".//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, ".//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (
        By.XPATH,
        ".//input[@placeholder='* Телефон: на него позвонит курьер']",
    )
    NEXT_BUTTON = (By.XPATH, ".//button[text()='Далее']")
    METRO_STATION = ".//div[text()='{}']"

    DATE_INPUT = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, ".//div[text()='* Срок аренды']")
    RENTAL_PERIOD_OPTION = ".//div[text()='{}']"
    BLACK_COLOR_CHECKBOX = (By.ID, "black")
    GREY_COLOR_CHECKBOX = (By.ID, "grey")
    COMMENT_INPUT = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")
    BACK_BUTTON = (By.XPATH, ".//button[text()='Назад']")
    ORDER_BUTTON = (By.XPATH, ".//button[text()='Заказать']")
    FORM_ORDER_BUTTON = (
        By.XPATH,
        ".//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']",
    )
    CONFIRM_ORDER_BUTTON = (By.XPATH, ".//button[text()='Да']")
    SUCCESS_POPUP = (
        By.XPATH,
        ".//div[contains(@class, 'Order_ModalHeader') and contains(., 'Заказ оформлен')]",
    )
