import allure

from locators.main_page_locators import MainPageLocators

from pages.main_page import MainPage

from Urls import Urls


class TestNavigation:
    
    @allure.title('Переход с главной на "Лента заказов" по кнопке в шапке')
    def test_navigation_from_constructor_to_orders_list_by_order_list_button(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_on_orders_list_button()
        main_page.wait_for_open_page(Urls.ORDER_PAGE_URL)

    @allure.title('Переход из "Ленты заказов" в Конструктор по кнопке в шапке')
    def test_navigation_from_orders_list_to_constructor_by_constructor_button(self, driver):
        main_page = MainPage(driver)
        main_page.open_page(Urls.ORDER_PAGE_URL)
        main_page.click_on_constructor_button()
        main_page.wait_for_open_page(Urls.MAIN_PAGE_URL)
        main_page.wait_for_load_element(MainPageLocators.CONSTRUCTOR_HEADER)