from selenium.webdriver.common.by import By


class MainPageLocators:
    
    # Заголовок конструктора с текстом "Соберите бургер"
    CONSTRUCTOR_HEADER = (By.XPATH, ".//*[text()='Соберите бургер']")
    # Состав бургера(сбор бургера)
    ORDER_BASKET = (By.XPATH, ".//ul[contains(@class, 'BurgerConstructor_basket__list')]")
    # Счетчик ингредиентов
    INGREDIENT_COUNT = (By.XPATH, ".//ul[1]/a[1]//p[contains(@class, 'num')]")  
     # Локатор для кнопки "Войти в аккаунт"
    LOGIN_INTO_ACCOUNT_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    # Локатор для кнопки "Оформить заказ"
    MAKE_ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")
    # Локатор для всплывающего окна с деталями
    INGREDIENT_DETAILS = (By.XPATH, ".//h2[text()='Детали ингредиента']")
    # Локатор "крестика" всплывающего окна с деталями
    CLOSE_BUTTON = (By.XPATH, ".//button[contains(@class, 'close')]")
    # Идентификатор заказа
    ORDER_IDENTIFICATE = (By.XPATH, '//p[text()="идентификатор заказа"]')
    # Номер заказа  
    ORDER_ID = (By.CLASS_NAME, "Modal_modal__title_shadow__3ikwq")
    # "Крестик" модального окна
    CLOSE_MODAL_ORDER = (By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]"
        "//button[contains(@class, 'Modal_modal__close')]")
    # Локатор для булки "Краторная булка N-200i"
    BUN_INGREDIENT = (By.XPATH, './/p[text()="Краторная булка N-200i"]')
     # Счётчик конкретного ингредиента — соуса "Space Sauce"
    SAUCE_COUNTER = (By.XPATH, ".//p[text()='Соус фирменный Space Sauce']/ancestor::a//p[contains(@class, 'num')]")
    # Локатор для соуса "Space Sauce"
    SAUCE_INGREDIENT = (By.XPATH, ".//p[text()='Соус фирменный Space Sauce']")

    