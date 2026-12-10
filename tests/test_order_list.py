import time

import allure
import pytest

from locators.order_page_locators import OrderPageLocators


class TestOrderList:

    @allure.title('Созданный заказ отображается в «Истории заказов» профиля и в «Ленте заказов»')
    @allure.description('Создаём заказ и проверяем, что он есть в истории заказов в ЛК и в ленте заказов')
    def test_find_order_in_list(self, pages,cabinet, feed, login):
        
        pages.add_ingredients_to_order()
        pages.click_on_orders_button()
        pages.check_show_window_with_order_id()
        order_number = pages.get_with_order_id()
        pages.click_close_modal_order()
        pages.click_on_account()
        cabinet.click_order_history_button()
        is_order_id_found_at_history = cabinet.is_order_id_found_at_history(order_number)
        pages.click_on_orders_list_button()
        is_order_id_found_at_feed = feed.is_order_id_found_at_feed(order_number)
        
        assert is_order_id_found_at_history and is_order_id_found_at_feed, "Заказы в истории и в ленте не совпадают"
        

    @allure.title('После создания заказа увеличивается счётчик «Выполнено за все время» / «Выполнено за сегодня»')
    @allure.description('Сверяем значение счётчика до и после создания заказа, после создания значение должно увеличиться')
    @pytest.mark.parametrize('counter', [OrderPageLocators.TOTAL_ORDER_COUNT, OrderPageLocators.DAILY_ORDER_COUNT])
    def test_today_orders_counter(self, pages, login, counter):

        time.sleep(3)
        pages.click_on_orders_list_button()
        prev_counter_value = pages.get_total_order_count_daily(counter)
        pages.click_constructor_button() 
        pages.add_ingredients_to_order()
        pages.click_on_orders_button()
        pages.click_close_modal_order()
        pages.click_on_orders_list_button()
        current_counter_value = pages.get_total_order_count_daily(counter)

        assert current_counter_value > prev_counter_value, "Счётчик не сработал"

    @allure.title('Номер нового заказа отображается в разделе «В работе»')
    @allure.description('Получаем номер нового заказа и проверяем, что он появился в разделе «В работе»')
    def test_new_order_appears_in_work_list(self, pages, login):

        pages.add_ingredients_to_order()
        pages.click_on_orders_button()
        order_number = pages.get_with_order_id()
        pages.click_close_modal_order()
        pages.click_on_orders_list_button()
        user_order_number = pages.get_user_order(order_number)
        order_in_progress = pages.get_user_order_in_progress()
        
        assert user_order_number == order_in_progress




