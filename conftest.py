import pytest
import allure
from methods.user_methods import UserCreate
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.options import Options
from data import Urls


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
        driver.set_window_size(1366, 768)
        driver.get(Urls.url_main)
    elif request.param == "firefox":
        driver = webdriver.Firefox()
        driver.set_window_size(1366, 768)
        driver.get(Urls.url_main)
    yield driver
    driver.quit()


@allure.title('Фикстура регестрирует пользователя с фейковыми данными и удаляет его после теста')
@pytest.fixture

def registered_and_del_create_user():
    user_payload = UserCreate.generate_user_data()
    create_user_data = UserCreate.register_new_user(user_payload)
    success = create_user_data['success']
    access_token = create_user_data['accessToken']
    email = create_user_data['email']
    password = create_user_data['password']

    yield {'success':success,'access_token': access_token,'email': email,'password': password}

    UserCreate.del_new_user(access_token)



