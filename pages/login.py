from playwright.sync_api import sync_playwright, expect
from locators.login import Loc
import allure

class Login:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Input valid email')
    def input_email(self, username):
        self.driver.locator(Loc.input_email).fill(username)

    @allure.step('Input Valid Password')
    def input_password(self, password):
        self.driver.locator(Loc.input_password).fill(password)

    @allure.step('Click Login Button')
    def click_submit_button(self):
        self.driver.locator(Loc.btn_submit).click()

    @allure.step('login otomatis')
    def login(self, username, password):
        self.input_email(username)
        self.input_password(password)
        self.click_submit_button()



