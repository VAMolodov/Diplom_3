from selenium.webdriver.common.by import By

class EntryFormLocators:

    # поле email
    input_email = (By.XPATH, '//label[text()="Email"]/following-sibling::input')
    # поле пароль
    input_pass = (By.XPATH, '//input[@name = "Пароль"]')
    # кнопка войти
    login_button = (By.XPATH, '//button[text()="Войти"]')