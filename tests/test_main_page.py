
from page_objects.main_page import MainPage
from page_objects.order_feed_page import OrderFeedPage
from conftest import *
import allure


class TestMainPage:
    @allure.title('Проверка перехода по клику на «Конструктор»')
    def test_click_through_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.main_page_loading_wait()
        main_page.click_header_feed_button()
        main_page.main_page_loading_wait()
        main_page.click_on_button_constructor()
        assert 'Соберите бургер' in main_page.get_text_on_title_of_constructor()

    @allure.title('Проверка перехода по клику на раздел «Лента заказов»')
    def test_click_through_order_feed(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.main_page_loading_wait()
        main_page.click_header_feed_button()
        assert 'Лента заказов' in main_page.get_text_on_title_of_order_feed()


    @allure.title('Проверка отображения окна "Детали ингредиента" при клике на ингредиент')
    def test_visibility_popup_window_details_of_ingredient(self, driver):
        main_page = MainPage(driver)
        main_page.main_page_loading_wait()
        main_page.click_on_ingredient()
        assert  main_page.check_visibility_popup_window_details_ingredient()

    @allure.title('Проверка закрытия окна "Детали ингредиента" кликом по крестику')
    def test_close_popup_window_details_of_ingredient(self, driver):
        main_page = MainPage(driver)
        main_page.main_page_loading_wait()
        main_page.click_on_ingredient()
        main_page.close_popup_window_details_of_ingredient()
        assert  main_page.check_not_visibility_popup_window_details_ingredient()


    @allure.title('Проверка счетчика добавленного ингредиента')
    def test_ingredient_counter(self, driver):
        main_page = MainPage(driver)
        main_page.main_page_loading_wait()
        main_page.drag_an_ingredient_to_order()
        assert  main_page.ingredient_counter() == '2'