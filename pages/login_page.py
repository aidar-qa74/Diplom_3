import allure

import data_test_acc

from locators.login_page_locators import LoginPageLocators
from locators.main_page_locators import MainPageLocators

from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step('Перейти на страницу авторизации по кнопке "Войти в аккаунт"')
    def click_login_into_account_button(self):
        self.move_to_element_and_click(MainPageLocators.LOGIN_INTO_ACCOUNT_BUTTON)

    @allure.step('Заполняем поле "email"')
    def set_email_field(self, user_email):
        self.wait_for_element_to_be_clickable(LoginPageLocators.EMAIL_INPUT_FORM)
        self.click_element(LoginPageLocators.EMAIL_INPUT_FORM)
        self.set_text_in_field(LoginPageLocators.EMAIL_INPUT_FORM, user_email)

    @allure.step('Заполняем поле "Пароль"')
    def set_password_field(self, user_password):
        self.wait_for_element_to_be_clickable(LoginPageLocators.PASSWORD_INPUT_FORM)
        self.click_element(LoginPageLocators.PASSWORD_INPUT_FORM)
        self.set_text_in_field(LoginPageLocators.PASSWORD_INPUT_FORM, user_password)

    @allure.step('Нажимаем кнопку «Войти»')
    def click_login_button(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON_FORM)  

    @allure.step('Авторизация')
    def login(self):
        self.click_login_into_account_button()
        self.set_email_field(data_test_acc.test_user_login)
        self.set_password_field(data_test_acc.test_user_password)
        self.click_login_button()
        self.wait_for_element_to_be_clickable(MainPageLocators.MAKE_ORDER_BUTTON)

    @allure.step('Проверяем переход на страницу Авторизации')
    def check_switch_on_login_page(self):
        self.wait_for_load_element(LoginPageLocators.LOGIN_TEXT)
        return self.current_url
