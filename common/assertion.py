from playwright.sync_api import sync_playwright, expect
from locators.product import Loc
import allure

class Assertion:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Product pages - Check title')
    def check_url_and_title(self):
        expect(self.driver).to_have_url("https://test.kelasotomesyen.com/products")
        title = self.driver.title()
        assert title == 'Kelas Otomesyen Test App'

    # @allure.step('Login - check blank username')
    # def check_username(self):
    #     title = self.driver.title()
    #     assert title == 'Please fill out this field'
    
   