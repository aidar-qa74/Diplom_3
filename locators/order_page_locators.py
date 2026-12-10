from selenium.webdriver.common.by import By


class OrderPageLocators:
    

    #Заголовок "Лента заказов"
    FORM_TITLE = (By.XPATH, ".//h1[text() = 'Лента заказов']")
    # Ссылка на заказ 
    ORDER_LINK = (By.XPATH, ".//a[contains(@class, 'OrderHistory_link')]")
     # Номер заказа в окне подтверждения
    ORDER_ID_NUMBER = (By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]"
        "//h2[contains(@class, 'text_type_digits-large')]")
    # Номер в разделе "В работе" ленты заказов
    NUMBER_IN_PROGRESS = (
        By.XPATH,
        ".//p[contains(text(), 'В работе')]"
        "/following-sibling::ul[2]//li[contains(@class, 'text_type_digits-default')]")
    # Счётчик "Выполнено за все время"
    TOTAL_ORDER_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    # Счётчик "Выполнено за сегодня"
    DAILY_ORDER_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    # Список всех заказов в "Лента Заказов"
    ALL_ORDERS_AT_FEED = (By.XPATH, ".//ul[contains(@class, 'OrderFeed_list')]")