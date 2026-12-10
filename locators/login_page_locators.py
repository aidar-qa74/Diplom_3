from selenium.webdriver.common.by import By


class LoginPageLocators:

    # Локатор для поля ввода эл. почты в форме регистрации/входа
    EMAIL_INPUT_FORM = (By.XPATH, ".//label[text()='Email']/following-sibling::input")   
    # Локатор для поля ввода пароля в форме регистрации/входа
    PASSWORD_INPUT_FORM = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input")
    # Локатор для кнопки "Войти" в форме входа
    LOGIN_BUTTON_FORM = (By.XPATH, ".//button[text()='Войти']")
    # Заголовок формы авторизации
    LOGIN_TEXT = (By.XPATH, ".//h2[text()='Вход']")
