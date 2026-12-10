
from selenium.webdriver.common.by import By


class CabinetPageLocators:

    #Локатор кнопки "История заказов" в Личном кабинете
    ORDER_HISTORY_BUTTON = (By.XPATH, ".//a[text()='История заказов']")
    #Список всех заказов
    ALL_ORDERS_AT_HISTORY = (By.XPATH, ".//ul[contains(@class, 'OrderHistory_list')]")