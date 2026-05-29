import allure
import pytest

from data import ORDER_DATA
from pages.main_page import MainPage
from pages.order_page import OrderPage
from urls import BASE_URL


ORDER_SCENARIOS = [
    pytest.param(MainPage.click_top_order_button, ORDER_DATA[0], id="top_order_button"),
    pytest.param(
        MainPage.click_bottom_order_button,
        ORDER_DATA[1],
        id="bottom_order_button",
    ),
]


class TestOrder:
    @allure.title("Успешное оформление заказа самоката")
    @pytest.mark.parametrize("click_order_button, order_data", ORDER_SCENARIOS)
    def test_successful_scooter_order(self, driver, click_order_button, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_page(BASE_URL)
        click_order_button(main_page)

        order_page.fill_first_form(order_data)
        order_page.click_next_button()
        order_page.fill_second_form(order_data)
        order_page.click_order_button()
        order_page.confirm_order()

        assert "Заказ оформлен" in order_page.get_success_popup_text()
