import allure
from page_objects.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    @allure.step('Дождаться загрузки страницы')
    def main_page_loading_wait(self):
        self.wait_for_element_hide(MainPageLocators.OVERLAY)

    @allure.step('Кликнуть по кнопке "Конструктор" в хэдере')
    def click_on_button_constructor(self):
        self.wait_for_element(MainPageLocators.header_of_page_constructor)
        self.click_on_element(MainPageLocators.header_of_page_constructor)

    @allure.step('Кликнуть по кнопке "Лента заказов" в хэдере')
    def click_header_feed_button(self):
        self.wait_for_element(MainPageLocators.button_order_feed_in_header)
        self.click_on_element(MainPageLocators.button_order_feed_in_header)

    @allure.step('Получение главного заголовка конструктора')
    def get_text_on_title_of_constructor(self):
        return self.get_text_on_element(MainPageLocators.constructor_title)
    
    @allure.step('Получение главного заголовка ленты заказов')
    def get_text_on_title_of_order_feed(self):
        return self.get_text_on_element(MainPageLocators.order_feed_title)
    
    
    @allure.step('Кликнуть по ингредиенту')
    def click_on_ingredient(self):
        self.wait_for_element(MainPageLocators.ingredient_1)
        self.click_on_element(MainPageLocators.ingredient_1)

    @allure.step('Проверить отображение окна "Детали ингредиента"')
    def check_visibility_popup_window_details_ingredient(self):
        return self.check_displaying_of_element(MainPageLocators.header_of_ingredient_details_window)

    @allure.step('Закрыть окно "Детали ингредиента"')
    def close_popup_window_details_of_ingredient(self):
        self.wait_for_element(MainPageLocators.button_close_details_window)
        self.click_on_element(MainPageLocators.button_close_details_window)

    @allure.step('Проверить, что окно "Детали ингредиента" не отображается')
    def check_not_visibility_popup_window_details_ingredient(self):
        self.wait_for_closing_of_element(MainPageLocators.header_of_ingredient_details_window)
        return not self.check_displaying_of_element(MainPageLocators.header_of_ingredient_details_window)
        
        
    @allure.step('Перетащить ингредиент в заказ')
    def drag_an_ingredient_to_order (self):
        source = self.find_element_with_wait(MainPageLocators.ingredient_1)
        target = self.find_element_with_wait(MainPageLocators.constructor_basket)
        self.drag_and_drop_element(source, target)

    @allure.step('Получить количество с счетчик ингредиента')
    def ingredient_counter(self):
        self.wait_for_element(MainPageLocators.count_of_ingredient)
        return self.get_text_on_element(MainPageLocators.count_of_ingredient)