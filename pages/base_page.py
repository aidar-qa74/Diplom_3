import allure

from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.base_page_locators import BasePageLocators

from Urls import Urls


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем страницу')
    def open_page(self, page_url):
        self.driver.get(page_url)

    @allure.step('Ищем текст элемента')
    def get_text(self, locator):
        return self.find_element(locator).text

    @allure.step('Ожидание загрузки элемента')
    def wait_for_load_element(self, locator):
        return WebDriverWait(self.driver, 20).until(expected_conditions.visibility_of_element_located(locator))

    
    @allure.step('Дождаться кликабельности элемента')
    def wait_for_element_to_be_clickable(self, locator):
        WebDriverWait(self.driver, 20).until(expected_conditions.element_to_be_clickable(locator))
        
    @allure.step('Ожидание закрытия элемента')
    def wait_for_close_element(self, locator) -> object:
        return WebDriverWait(self.driver, 20).until(expected_conditions.invisibility_of_element(locator))
   
    @allure.step('Ожидание открытия страницы при переходе по ссылке')
    def wait_for_open_page(self, page_url):
        return WebDriverWait(self.driver, 20).until(expected_conditions.url_to_be(page_url))

    @allure.step('Ищем элемент')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @property
    def is_firefox(self):
        #Определяем браузер по capabilities драйвера
        return self.driver.capabilities.get('browserName') == 'firefox'

    @allure.step('Кликаем на элемент через JS')
    def js_click(self, locator):
        element = self.wait_for_load_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Кликаем на элемент')
    def click_element(self, locator):
        if self.is_firefox:
            # Firefox: JS-клик, чтобы оверлей модалки не перехватывал клик
            self.js_click(locator)
        else:
            # Chrome: обычный клик — реалистичное поведение пользователя
            self.find_element(locator).click()

    @allure.step('Вводим текст в поле')
    def set_text_in_field(self, locator, value):
        self.find_element(locator).send_keys(value)

    @allure.step('Кликаем на кнопку "Лента Заказов"')
    def click_on_orders_list_button(self):
        self.click_element(BasePageLocators.ORDER_LIST_BUTTON)
        self.wait_for_open_page(Urls.ORDER_PAGE_URL)

    @allure.step('Кликаем на кнопку "Конструктор"')
    def click_on_constructor_button(self):
        self.click_element(BasePageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Кликаем на кнопку "Личный Кабинет"')
    def click_on_account(self):
        self.click_element(BasePageLocators.ACCOUNT_BUTTON_HEADER)

    @allure.step('Получить текущий текст локатора')
    def get_actually_text(self, locator):
        return self.wait_for_load_element(locator).text

    @allure.step('Переместиться до элемента и кликнуть')
    def move_to_element_and_click(self, locator):
        element = self.driver.find_element(*locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().perform()

    HTML5_DRAG_SCRIPT = """
        const dragAndDrop = (source, target) => {
            const dataTransfer = new DataTransfer();
            source.dispatchEvent(new DragEvent('dragstart', {dataTransfer, bubbles: true}));
            target.dispatchEvent(new DragEvent('dragover',  {dataTransfer, bubbles: true}));
            target.dispatchEvent(new DragEvent('drop',      {dataTransfer, bubbles: true}));
            source.dispatchEvent(new DragEvent('dragend',   {dataTransfer, bubbles: true}));
        };
        dragAndDrop(arguments[0], arguments[1]);
    """
    @allure.step('Перетащить элемент')
    def drag_and_drop_on_element(self, locator_one, locator_two):
        self.wait_for_load_element(locator_one)
        self.wait_for_load_element(locator_two)
        draggable = self.find_element(locator_one)
        droppable = self.find_element(locator_two)
        if self.is_firefox:
            # Firefox не отрабатывает HTML5 drag-and-drop через ActionChains
            self.driver.execute_script(self.HTML5_DRAG_SCRIPT, draggable, droppable)
        else:
            ActionChains(self.driver).drag_and_drop(draggable, droppable).perform()

    @allure.step('Получаем ссылку')
    def get_current_url(self):
        return self.driver.current_url
    
    