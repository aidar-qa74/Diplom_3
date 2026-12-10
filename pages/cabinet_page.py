import allure

from locators.cabinet_page_locators import CabinetPageLocators

from pages.base_page import BasePage


class CabinetPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Кликаем на кнопку "История заказов" в ЛК')
    def click_order_history_button(self):
        self.wait_for_element_to_be_clickable(CabinetPageLocators.ORDER_HISTORY_BUTTON)
        self.click_element(CabinetPageLocators.ORDER_HISTORY_BUTTON)
    
    @allure.step('Ищем номер заказа в истории заказов')
    def is_order_id_found_at_history(self, order_number):
        self.wait_for_load_element(CabinetPageLocators.ALL_ORDERS_AT_HISTORY)
        return order_number in self.driver.find_element(*CabinetPageLocators.ALL_ORDERS_AT_HISTORY).text