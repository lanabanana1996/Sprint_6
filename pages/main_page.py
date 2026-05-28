import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Закрыть cookie-баннер, если он отображается")
    def accept_cookies_if_visible(self):
        self.click_if_visible(MainPageLocators.COOKIE_ACCEPT_BUTTON)

    @allure.step("Кликнуть по верхней кнопке заказа")
    def click_top_order_button(self):
        self.accept_cookies_if_visible()
        self.click_element(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step("Кликнуть по нижней кнопке заказа")
    def click_bottom_order_button(self):
        self.accept_cookies_if_visible()
        try:
            self.scroll_to_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
        except TimeoutException:
            self.driver.refresh()
            self.wait_page_loaded()
            self.accept_cookies_if_visible()
            self.scroll_to_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
        self.click_element(MainPageLocators.BOTTOM_ORDER_BUTTON)

    @allure.step("Кликнуть по вопросу FAQ с индексом {question_index}")
    def click_faq_question(self, question_index):
        self.accept_cookies_if_visible()
        question_locator = (
            By.XPATH,
            MainPageLocators.FAQ_QUESTION.format(question_index),
        )
        try:
            self.scroll_to_element(MainPageLocators.FAQ_SECTION)
        except TimeoutException:
            self.driver.refresh()
            self.wait_page_loaded()
            self.accept_cookies_if_visible()
            self.scroll_to_element(MainPageLocators.FAQ_SECTION)
        self.click_element(question_locator)

    @allure.step("Получить текст ответа FAQ с индексом {answer_index}")
    def get_faq_answer_text(self, answer_index):
        answer_locator = (
            By.XPATH,
            MainPageLocators.FAQ_ANSWER.format(answer_index),
        )
        return self.get_text(answer_locator)

    @allure.step("Кликнуть по логотипу Самоката")
    def click_scooter_logo(self):
        self._click_header_logo(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Кликнуть по логотипу Яндекса")
    def click_yandex_logo(self):
        self._click_header_logo(MainPageLocators.YANDEX_LOGO)

    def _click_header_logo(self, locator):
        try:
            self.click_element(locator)
        except TimeoutException:
            self.driver.refresh()
            self.wait_page_loaded()
            self.click_element(locator)
