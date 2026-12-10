from selenium.webdriver.common.by import By


class BasePageLocators:
    
    # Локатор для кнопки "Конструктор" в меню навигации сайта
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//p[text()='Конструктор']")
    # Локатор для кнопки "Лента заказов" в меню навигации сайта
    ORDER_LIST_BUTTON = (By.XPATH, "//a[@href='/feed' or .//p[normalize-space()='Лента Заказов']]")
     # Локатор для кнопки "Личный Кабинет" в меню навигации сайта
    ACCOUNT_BUTTON_HEADER = (By.XPATH, ".//p[text()='Личный Кабинет']")
