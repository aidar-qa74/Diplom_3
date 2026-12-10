import pytest

from selenium import webdriver

from pages.cabinet_page import CabinetPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.order_page import OrderPage


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):

    if request.param == "chrome":
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def pages(driver):

    main_page = MainPage(driver)
    main_page.open_main_page()  # браузер сразу открывает главную
    return main_page

@pytest.fixture(scope='function')
def login(driver, pages):
    
    login_page = LoginPage(driver)
    login_page.login()

@pytest.fixture
def cabinet(driver):
    return CabinetPage(driver)

@pytest.fixture
def feed(driver):
    return OrderPage(driver)