from selenium.webdriver.common.by import By

class OrderFeedLocators:
    # Счетчик заказов "Выполнено за все время"
    counter_completed_in_all_time = (By.XPATH, '//p[text()="Выполнено за все время:"]/following-sibling::p')

    # Счетчик заказов "Выполнено за сегодня"
    counter_completed_in_today = (By.XPATH, '//p[text()="Выполнено за сегодня:"]/following-sibling::p')

    # Заказ в разделе "В работе"
    order_in_progress = (By.XPATH, '//ul[contains(@class, '
                                             '"OrderFeed_orderListReady")]/li[contains(@class, '
                                             '"text_type_digits-default")]')

    # кнопка офорить заказ
    button_place_an_order = (By.XPATH, './/button[text()="Оформить заказ"]')

    # Кнопка с крестиком, закрывающая окно подтвержденного заказа
    button_close_confirmation = (By.XPATH, '//section[contains(@class, "Modal_modal_opened")'
                                           ']//button[contains(@class, "close")]')
    
    # номер заказа в всплывающем окне при создании заказа
    order_number_popup_window = (By.XPATH, '//section[contains(@class, "Modal_modal_opened")]//h2')