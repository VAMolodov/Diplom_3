from selenium.webdriver.common.by import By

class MainPageLocators:


    # Кнопка "Конструктор" в шапке сайта
    header_of_page_constructor = (By.XPATH, '//p[text() = "Конструктор"]')

    # Заголовок раздела "Конструктор"
    constructor_title = (By.XPATH, '//h1[text()="Соберите бургер"]')

    # Кнопка "Лента заказов"
    button_order_feed_in_header = (By.XPATH, '//p[text()="Лента Заказов"]')

    # Заголовок раздела "Лента заказов"
    order_feed_title = (By.XPATH, '//h1[text()="Лента заказов"]')

    # Ингредиент
    ingredient_1 = (By.XPATH, '//p[contains(text(),"Флюоресцентная булка")]')

    # Заголовок окна "Детали ингредиента"
    #header_of_ingredient_details_window = (By.XPATH, '//h2[contains(@class, "Modal_modal__title") and contains(text(), "Детали ингредиента")]')
    header_of_ingredient_details_window = (By.XPATH, '//h2[text()="Детали ингредиента"]')
    
    # Кнопка с крестиком, закрывающая окно "Детали ингредиента"
    button_close_modal = (By.XPATH, '//section[contains(@class,"Modal_modal_opened")]//button[contains(@class, "close")]')


    # Кнопка с крестиком, закрывающая окно подтвержденного заказа
    button_close_details_window = (By.XPATH, '//section[contains(@class, "Modal_modal_opened")'
                                           ']//button[contains(@class, "close")]')
    
    OVERLAY = By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]/parent::div"

    # Корзина конструктора
    constructor_basket = (By.XPATH, '//section[contains(@class, "BurgerConstructor_basket")]')

    # Кнопка "Войти в аккаунт" на главной
    button_account_in_main = By.XPATH, './/button[text() = "Войти в аккаунт"]'

    # Количество  в заказе (счетчик)
    count_of_ingredient = (By.XPATH, './/a[@class="BurgerIngredient_ingredient__1TVf6 ml-4 mr-4 mb-8"]//p['
                                     '@class="counter_counter__num__3nue1"][1]')