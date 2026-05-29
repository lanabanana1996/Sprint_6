import allure
import pytest

from data import FAQ_DATA
from pages.main_page import MainPage
from urls import BASE_URL


class TestFaq:
    @allure.title("FAQ: вопрос открывается и показывает корректный ответ")
    @pytest.mark.parametrize("question_index, expected_answer", FAQ_DATA)
    def test_faq_dropdown_opens_correct_text(
        self,
        driver,
        question_index,
        expected_answer,
    ):
        main_page = MainPage(driver)

        main_page.open_page(BASE_URL)
        main_page.click_faq_question(question_index)

        assert main_page.get_faq_answer_text(question_index) == expected_answer
