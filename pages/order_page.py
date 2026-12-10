import allure
from locators.order_page_locators import OrderPageLocators

from pages.base_page import BasePage

from Urls import Urls


class OrderPage(BasePage):

    @allure.step("Проверка нахождение идентификатора заказа в истории")
    def is_order_id_found_at_history(self, order_number):
        return self.check_order_id(order_number, OrderPageLocators.ALL_ORDERS_AT_HISTORY)

    @allure.step("Проверка нахождение идентификатора заказа в ленте")
    def is_order_id_found_at_feed(self, order_number):
        return self.check_order_id(order_number, OrderPageLocators.ALL_ORDERS_AT_FEED)

    @allure.step("Получение количества заказов")
    def get_order_count(self, locator):
        return self.get_actually_text(locator)

    @allure.step('Получаем номер заказа')
    def get_user_order(self, orders_numbers):
        order_refactor = f'0{orders_numbers}'
        self.wait_for_load_element(OrderPageLocators.NUMBER_IN_PROGRESS, order_refactor)
        return order_refactor

    @allure.step('Получаем номер заказа в работе')
    def get_user_order_in_progress(self):
        return self.get_actually_text(OrderPageLocators.NUMBER_IN_PROGRESS)

    @allure.step('Ищем номер заказа в ленте заказов')
    def is_order_id_found_at_feed(self, order_number):
        self.wait_for_load_element(OrderPageLocators.ALL_ORDERS_AT_FEED)
        return order_number in self.driver.find_element(*OrderPageLocators.ALL_ORDERS_AT_FEED).text
       

   
    
    

   
    

    

    

    

    
