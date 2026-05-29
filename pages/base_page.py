import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    DEFAULT_TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть страницу: {url}")
    def open_page(self, url):
        self.driver.get(url)
        self.wait_page_loaded()

    @allure.step("Обновить страницу")
    def refresh_page(self):
        self.driver.refresh()
        self.wait_page_loaded()

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Найти элемент: {locator}")
    def find_element(self, locator, timeout=DEFAULT_TIMEOUT):
        return self.wait_visible(locator, timeout)

    @allure.step("Кликнуть по элементу: {locator}")
    def click_element(self, locator, timeout=DEFAULT_TIMEOUT):
        element = self.wait_visible(locator, timeout)
        self.scroll_to_element(element)
        element = self.wait_clickable(locator, timeout)
        element.click()

    @allure.step("Кликнуть по левой части элемента: {locator}")
    def click_element_left_side(self, locator, timeout=DEFAULT_TIMEOUT):
        element = self.wait_visible(locator, timeout)
        self.scroll_to_element(element)
        element = self.wait_clickable(locator, timeout)
        x_offset = min(20, element.size["width"] // 4) - element.size["width"] // 2
        ActionChains(self.driver).move_to_element_with_offset(
            element,
            x_offset,
            0,
        ).click().perform()

    @allure.step("Ввести текст в поле: {locator}")
    def send_keys(self, locator, text, timeout=DEFAULT_TIMEOUT, clear=True):
        element = self.wait_visible(locator, timeout)
        self.scroll_to_element(element)
        if clear:
            element.clear()
        element.send_keys(text)

    @allure.step("Дождаться элемента: {locator}")
    def wait_for_element(self, locator, timeout=DEFAULT_TIMEOUT):
        return self.wait_visible(locator, timeout)

    @allure.step("Получить текст элемента: {locator}")
    def get_text(self, locator, timeout=DEFAULT_TIMEOUT):
        return self.wait_visible(locator, timeout).text

    @allure.step("Дождаться видимости элемента: {locator}")
    def wait_visible(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Дождаться присутствия элемента: {locator}")
    def wait_presence(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    @allure.step("Дождаться кликабельности элемента: {locator}")
    def wait_clickable(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Дождаться полной загрузки страницы")
    def wait_page_loaded(self, timeout=DEFAULT_TIMEOUT):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script("return document.readyState")
            == "complete"
        )

    @allure.step("Прокрутить страницу к элементу")
    def scroll_to_element(self, target):
        element = self.find_element(target) if isinstance(target, tuple) else target
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element,
        )
        return element

    @allure.step("Переключиться на новое окно")
    def switch_to_new_window(self, timeout=DEFAULT_TIMEOUT):
        current_window = self.driver.current_window_handle
        WebDriverWait(self.driver, timeout).until(EC.number_of_windows_to_be(2))
        for window in self.driver.window_handles:
            if window != current_window:
                self.driver.switch_to.window(window)
                return

    @allure.step("Дождаться URL: {url}")
    def wait_url_to_be(self, url, timeout=DEFAULT_TIMEOUT):
        WebDriverWait(self.driver, timeout).until(EC.url_to_be(url))

    @allure.step("Дождаться, что URL содержит: {text}")
    def wait_url_contains(self, text, timeout=DEFAULT_TIMEOUT):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(text))

    def click_if_visible(self, locator, timeout=3):
        try:
            self.click_element(locator, timeout)
        except TimeoutException:
            return False
        return True
