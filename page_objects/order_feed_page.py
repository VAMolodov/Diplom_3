import allure
from page_objects.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.entry_form_locators import EntryFormLocators
from locators.order_feed_locators import OrderFeedLocators

class OrderFeedPage(BasePage):

    
    @allure.step("Заполняем форму входа email и password данными созданного пользователя")
    def authorization_user_form(self, email, password):
        self.click_on_element(MainPageLocators.button_account_in_main)
        self.send_keys_to_input(EntryFormLocators.input_email, email)
        self.send_keys_to_input(EntryFormLocators.input_pass, password)
        self.click_on_element(EntryFormLocators.login_button)

    @allure.step("Получаем количество заказов со счётчика «Выполнено за всё время»")
    def get_info_counter_completed_in_all_time(self):
        self.wait_for_element(OrderFeedLocators.counter_completed_in_all_time)
        counter_all_time = int(self.get_text_on_element(OrderFeedLocators.counter_completed_in_all_time))
        return counter_all_time
    
    @allure.step('Добавляем ингридиенты')
    def drag_and_drop_ingredient_to_order(self):
        source_element = self.find_element_with_wait(MainPageLocators.ingredient_1)
        target_element = self.find_element_with_wait(MainPageLocators.constructor_basket)
        self.drag_and_drop_element(source_element, target_element)
        
    @allure.step('Кликнуть на кнопку создания заказа')
    def click_on_button_make_order(self):
        self.click_on_element(OrderFeedLocators.button_place_an_order)    

    @allure.step("Закрываем всплывающее окно оформления заказа")
    def close_order(self):
        self.click_on_element(OrderFeedLocators.button_close_confirmation)

    @allure.step("Получаем количество заказов с счётчика «Выполнено за сегодня»")
    def get_info_counter_completed_in_today(self):
        counter_today = int(self.get_text_on_element(OrderFeedLocators.counter_completed_in_today))
        return counter_today
    
    @allure.step("Получаем номер заказа с всплывающего окна оформления заказа")
    def get_order_number_popup_window(self):
        order_number_popup_window = int(self.get_text_on_element(OrderFeedLocators.order_number_popup_window))
        return order_number_popup_window
    
    @allure.step("Получаем список заказов из радела «В работе»")
    def get_list_of_orders_in_progress(self):
        list_of_orders_in_progress = self.get_text_on_element(OrderFeedLocators.order_in_progress)
        return list_of_orders_in_progress 