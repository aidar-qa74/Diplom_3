import allure
from selenium.webdriver import ActionChains

from locators.base_page_locators import BasePageLocators
from locators.main_page_locators import MainPageLocators
from locators.order_page_locators import OrderPageLocators

from pages.base_page import BasePage

from Urls import Urls


class MainPage(BasePage):
    @allure.step('Открываем главную страницу')
    def open_main_page(self):
        self.open_page(Urls.MAIN_PAGE_URL)

    @allure.step('Клик на ингредиент')
    def click_on_bun_ingredient(self):
        self.click_element(MainPageLocators.BUN_INGREDIENT)

    @allure.step('Проверяем, что появилось всплывающее окно с деталями ингредиента')
    def wait_for_ingredients_details_form(self):
        self.wait_for_load_element(MainPageLocators.INGREDIENT_DETAILS)
        return self.get_actually_text(MainPageLocators.INGREDIENT_DETAILS)

    @allure.step('Закрываем всплывающее окно крестиком')
    def click_close_button(self):
        self.move_to_element_and_click(MainPageLocators.CLOSE_BUTTON)

    @allure.step('Проверяем, что всплывающее окно с деталями ингредиента закрылось')
    def invisibility_ingredient_details(self):
        self.wait_for_close_element(MainPageLocators.INGREDIENT_DETAILS)
        return True

    @allure.step('Получаем значение счетчика ингредиента')
    def get_ingredient_count(self):
        return int(self.get_actually_text(MainPageLocators.SAUCE_COUNTER))

    @allure.step('Перетащить элемент')
    def drag_and_drop_on_element(self, locator_one, locator_two):
        self.wait_for_load_element(locator_one)
        self.wait_for_load_element(locator_two)
        draggable = self.driver.find_element(*locator_one)
        droppable = self.driver.find_element(*locator_two)
        if self.is_firefox:
            # Firefox не отрабатывает HTML5 drag-and-drop через ActionChains
            self.driver.execute_script(self.HTML5_DRAG_SCRIPT, draggable, droppable)
        else:
            ActionChains(self.driver).drag_and_drop(draggable, droppable).perform()

    @allure.step('Добавить ингридиент в заказ')
    def add_sauce_to_order(self):
        self.wait_for_element_to_be_clickable(MainPageLocators.SAUCE_INGREDIENT)
        self.drag_and_drop_on_element(MainPageLocators.SAUCE_INGREDIENT, MainPageLocators.ORDER_BASKET)   

    @allure.step('Проверяем, что заказ оформлен и появился идентификатор заказа')
    def wait_for_order_identificate(self):
        self.wait_for_load_element(MainPageLocators.ORDER_IDENTIFICATE)
        return self.get_actually_text(MainPageLocators.ORDER_IDENTIFICATE)

    @allure.step('Кликаем на кнопку "Оформить заказ"')
    def click_on_orders_button(self):
        self.click_element(MainPageLocators.MAKE_ORDER_BUTTON)

    @allure.step('Получаем номер заказа из окна подтверждения')
    def get_with_order_id(self):
        element = self.wait_for_load_element(OrderPageLocators.ORDER_ID_NUMBER)
        return element.text.strip().lstrip('#0') or '0'

    @allure.step('Кликаем на крестик в окне с идентификатором заказа')
    def click_close_modal_order(self):
        self.wait_for_load_element(MainPageLocators.CLOSE_MODAL_ORDER)
        self.click_element(MainPageLocators.CLOSE_MODAL_ORDER)
        self.wait_for_close_element(MainPageLocators.CLOSE_MODAL_ORDER)

    @allure.step('Кликаем на кнопку "Конструктор"')
    def click_constructor_button(self):
        self.click_element(BasePageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Нормализуем номер заказа')
    def get_user_order(self, order_number):
        return str(order_number).lstrip('0') or '0'

    @allure.step('Получаем номер заказа в разделе "В работе"')
    def get_user_order_in_progress(self):
        text = self.get_actually_text(OrderPageLocators.NUMBER_IN_PROGRESS)
        return text.strip().lstrip('#0') or '0'
    
    @allure.step('Проверяем, что открылось окно с идентификатором заказа')
    def check_show_window_with_order_id(self):
        self.wait_for_load_element(OrderPageLocators.ORDER_ID_NUMBER)
    
    @allure.step('Получаем значение счётчика выполненных заказов')
    def get_total_order_count_daily(self, counter):
        element = self.wait_for_load_element(counter)
        return int(element.text)

    @allure.step('Собираем заказ: булочка и соус')
    def add_ingredients_to_order(self):
        self.drag_and_drop_on_element(MainPageLocators.BUN_INGREDIENT,
                                      MainPageLocators.ORDER_BASKET)
        self.drag_and_drop_on_element(MainPageLocators.SAUCE_INGREDIENT,
                                      MainPageLocators.ORDER_BASKET)

   