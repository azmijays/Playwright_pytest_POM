from playwright.sync_api import sync_playwright, expect
import pytest   
import allure
from pages.login import Login
from pages.product import Product
from common.alert_component import Alertcomponent
from common.assertion import Assertion
from dotenv import load_dotenv
import os

load_dotenv()
email = os.getenv('EMAIL')
password = os.getenv('PASS')
inv_email = os.getenv('INV_EMAIL')
inv_password = os.getenv('INV_PASS')



@allure.title('Test Login Positive')
@allure.description('Memastikan login berhasil dengan username dan password yang benar')
@allure.severity(allure.severity_level.CRITICAL)
def test_login_positif(page):        

        login = Login(page)
        login.input_email(email)
        login.input_password(password)
        login.click_submit_button()

        assertion = Assertion(page)
        assertion.check_url_and_title()

        product = Product(page)
        product.check_user()


@allure.title('Test Login Negative - Invalid credential')
@allure.description('Memastikan login gagal dengan username dan password yang salah')        
@allure.severity(allure.severity_level.CRITICAL)
def test_login_invalid_credential(page):

        login = Login(page)
        login.input_email(inv_email)
        login.input_password(inv_password)
        login.click_submit_button()
        # Check Pop up error
        alert_component = Alertcomponent(page)
        alert_component.check_invalid_credential()

@allure.title('Test Login Negative - username kosong')
@allure.description('Memastikan login gagal dengan username kosong')        
@allure.severity(allure.severity_level.CRITICAL)
def test_login_username_blank(page):

        login = Login(page)
        login.input_password(password)
        login.click_submit_button()

        alert_component = Alertcomponent(page)
        alert_component.check_username_validation()

#coba
# @allure.title('Test Login Positive')
# @allure.description('Memastikan login berhasil dengan username dan password yang benar')
# @allure.severity(allure.severity_level.CRITICAL)
# def test_product(setup):        
#         product = Product(setup)
#         product.check_user()

    
