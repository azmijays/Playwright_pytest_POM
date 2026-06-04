from playwright.sync_api import sync_playwright, expect
from locators.login import Loc
import allure

class Alertcomponent:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('alert invalid credential')
    def check_invalid_credential(self):
        expect(self.driver.locator(Loc.error_login)).to_have_text('Invalid login credentials')


    def check_username_validation(self):
        validation_message = self.driver.locator(Loc.input_email).evaluate(
        "e => e.validationMessage")
        assert validation_message == "Please fill out this field."