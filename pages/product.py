from playwright.sync_api import sync_playwright, expect
from locators.product import Loc
import allure


class Product:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Check User')
    def check_user(self):
        expect(self.driver.locator(Loc.txt_username)).to_have_text('uno')   

    @allure.step('Click add product')
    def click_btn_add_product(self):
        self.driver.locator(Loc.btn_addproduct).click()
    
    @allure.step('Input product name')
    def input_product_name(self, nama_product):
        self.driver.locator(Loc.input_product).fill(nama_product)

    @allure.step('Input price')
    def input_product_price(self, harga):
        self.driver.locator(Loc.input_price).fill(harga)

    @allure.step('Input stock')
    def input_product_stock(self, stok):
        self.driver.locator(Loc.input_stock).fill(stok)

    @allure.step('Select option categori')
    def input_category(self, kategori):
        self.driver.locator(Loc.input_category).select_option(kategori)
    
    @allure.step('Input Description')
    def input_description(self, deskripsi):
        self.driver.locator(Loc.input_description).fill(deskripsi)

    @allure.step('Click button submit product')
    def click_btn_submit(self):
        self.driver.locator(Loc.btn_submit).click()
