import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Заполнить первую форму заказа")
    def fill_first_form(self, order_data):
        self.send_keys(OrderPageLocators.NAME_INPUT, order_data["name"])
        self.send_keys(OrderPageLocators.SURNAME_INPUT, order_data["surname"])
        self.send_keys(OrderPageLocators.ADDRESS_INPUT, order_data["address"])
        self.select_metro_station(order_data["metro"])
        self.send_keys(OrderPageLocators.PHONE_INPUT, order_data["phone"])

    @allure.step("Выбрать станцию метро: {station_name}")
    def select_metro_station(self, station_name):
        self.send_keys(OrderPageLocators.METRO_INPUT, station_name)
        station_locator = (
            By.XPATH,
            OrderPageLocators.METRO_STATION.format(station_name),
        )
        self.click_element(station_locator)

    @allure.step("Кликнуть кнопку Далее")
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнить вторую форму заказа")
    def fill_second_form(self, order_data):
        self.send_keys(OrderPageLocators.DATE_INPUT, order_data["date"])
        self.find_element(OrderPageLocators.DATE_INPUT).send_keys(Keys.ENTER)
        self.select_rental_period(order_data["period"])
        self.select_scooter_color(order_data["color"])
        self.send_keys(OrderPageLocators.COMMENT_INPUT, order_data["comment"])

    @allure.step("Выбрать срок аренды: {period}")
    def select_rental_period(self, period):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        period_locator = (
            By.XPATH,
            OrderPageLocators.RENTAL_PERIOD_OPTION.format(period),
        )
        self.click_element(period_locator)

    @allure.step("Выбрать цвет самоката: {color}")
    def select_scooter_color(self, color):
        color_locators = {
            "black": OrderPageLocators.BLACK_COLOR_CHECKBOX,
            "grey": OrderPageLocators.GREY_COLOR_CHECKBOX,
        }
        self.click_element(color_locators[color])

    @allure.step("Кликнуть кнопку Заказать в форме")
    def click_order_button(self):
        self.click_element(OrderPageLocators.FORM_ORDER_BUTTON)

    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step("Получить текст окна успешного заказа")
    def get_success_popup_text(self):
        return self.get_text(OrderPageLocators.SUCCESS_POPUP)
