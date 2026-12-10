import allure


class TestMainPage:

    @allure.title('При нажатии на ингредиент всплывает окно с информацией')
    @allure.description('При нажатии на ингредиент всплывает модальное окно с информацией об ингредиенте')
    def test_popup_of_ingredient(self, pages):
        
        pages.click_on_bun_ingredient()
        actually_text = pages.wait_for_ingredients_details_form()

        assert actually_text == "Детали ингредиента"

    @allure.title('При нажатии в модальном окне с информацией об ингредиенте на крестик окно закрывается')
    @allure.description('Нажимаем на крестик в правом верхнем углу окна и проверяем, что всплывающее окно закрылось')
    def test_close_ingredient_details_window(self, pages):
        
        pages.click_on_bun_ingredient()
        pages.click_close_button()

        assert pages.invisibility_ingredient_details() is True
        
    @allure.title('При добавлении ингредиента в заказ счетчик увеличивается')
    @allure.description('Проверяем, что после добавления ингредиента счетчик ингредиента изменился')
    def test_ingredient_counter(self, pages):
        
        prev_counter_value = pages.get_ingredient_count()
        pages.add_sauce_to_order()
        actual_value = pages.get_ingredient_count()
        
        assert actual_value > prev_counter_value