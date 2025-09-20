
from page_objects.main_page import MainPage
from page_objects.order_feed_page import OrderFeedPage
from conftest import *
import allure

class TestOrderFeed:
   
    @allure.title('Проверяется что при создании нового заказа счётчик «Выполнено за всё время» увеличивается')
    def test_completed_in_all_time_counter_is_incremented (self, driver, registered_and_del_create_user):
        email = registered_and_del_create_user['email']
        password = registered_and_del_create_user['password']
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.main_page_loading_wait()
        order_feed_page.authorization_user_form(email, password) 
        main_page.main_page_loading_wait()
        main_page.click_header_feed_button()
        before_orders_quantity_all_time = order_feed_page.get_info_counter_completed_in_all_time()
        main_page.click_on_button_constructor()
        main_page.main_page_loading_wait()
        order_feed_page.drag_and_drop_ingredient_to_order()
        order_feed_page.click_on_button_make_order()
        main_page.main_page_loading_wait()
        order_feed_page.close_order()
        main_page.main_page_loading_wait()
        main_page.click_header_feed_button()
        after_orders_quantity_all_time = order_feed_page.get_info_counter_completed_in_all_time()

        assert after_orders_quantity_all_time > before_orders_quantity_all_time

    @allure.title('Проверяется что при создании нового заказа счётчик «Выполнено за сегодня» увеличивается')
    def test_completed_in_today_counter_is_incremented (self, driver, registered_and_del_create_user):
        email = registered_and_del_create_user['email']
        password = registered_and_del_create_user['password']
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.main_page_loading_wait()
        order_feed_page.authorization_user_form(email, password)
        main_page.main_page_loading_wait()
        main_page.click_header_feed_button()
        before_orders_quantity_today = order_feed_page.get_info_counter_completed_in_today()
        main_page.click_on_button_constructor()
        main_page.main_page_loading_wait()
        order_feed_page.drag_and_drop_ingredient_to_order()
        order_feed_page.click_on_button_make_order()
        main_page.main_page_loading_wait()
        order_feed_page.close_order()
        main_page.main_page_loading_wait()
        main_page.click_header_feed_button()
        after_orders_quantity_today = order_feed_page.get_info_counter_completed_in_today()

        assert after_orders_quantity_today > before_orders_quantity_today

    @allure.title('Проверяется что после оформления заказа его номер появляется в разделе «В работе»')
    def test_number_appears_in_progress_section (self, driver, registered_and_del_create_user):
        email = registered_and_del_create_user['email']
        password = registered_and_del_create_user['password']
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.main_page_loading_wait()
        order_feed_page.authorization_user_form(email, password)
        main_page.main_page_loading_wait()
        order_feed_page.drag_and_drop_ingredient_to_order()
        order_feed_page.click_on_button_make_order()
        main_page.main_page_loading_wait()
        number_orders = order_feed_page.get_order_number_popup_window()
        order_feed_page.close_order()
        main_page.main_page_loading_wait()
        main_page.click_header_feed_button()
        main_page.main_page_loading_wait()
        list_of_orders_in_progress = order_feed_page.get_list_of_orders_in_progress()

        assert str(number_orders) in list_of_orders_in_progress


