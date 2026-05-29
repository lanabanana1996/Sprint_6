import allure

from pages.main_page import MainPage
from urls import BASE_URL, ORDER_URL


class TestLogoRedirects:
    @allure.title("Логотип Самоката ведёт на главную страницу")
    def test_scooter_logo_redirects_to_main_page(self, driver):
        main_page = MainPage(driver)

        main_page.open_page(ORDER_URL)
        main_page.click_scooter_logo()

        main_page.wait_url_to_be(BASE_URL)
        assert main_page.get_current_url() == BASE_URL

    @allure.title("Логотип Яндекса открывает Дзен в новом окне")
    def test_yandex_logo_redirects_to_dzen(self, driver):
        main_page = MainPage(driver)

        main_page.open_page(BASE_URL)
        main_page.click_yandex_logo()
        main_page.switch_to_new_window()

        main_page.wait_url_contains("dzen.ru")
        assert "dzen.ru" in main_page.get_current_url()
