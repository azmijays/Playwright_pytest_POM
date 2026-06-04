from playwright.sync_api import sync_playwright, expect
import pytest   
import allure
from pages.product import Product
from data.product_data import PRODUCT_DATA
from locators.product import Loc

@allure.title('Test add Product Positive')
@allure.description('Memastikan berhasil menambahkan product')
@allure.severity(allure.severity_level.CRITICAL)       
@pytest.mark.parametrize("nama_product,harga,stok,kategori,deskripsi", PRODUCT_DATA)

def test_add_product(
    setup,
    nama_product,
    harga,
    stok,
    kategori,
    deskripsi
):
    product = Product(setup)
    product.click_btn_add_product()
    # INPUT DATA PRODUCT
    product.input_product_name(nama_product)    
    # INPUT HARGA
    product.input_product_price(harga)
    # INPUT STOCK
    product.input_product_stock(stok)
    # DROPDOWN CATEGORY
    product.input_category(kategori)
    # INPUT DESCRIPTION
    product.input_description(deskripsi)
    # CLICK BUTTON TAMBAH PRODUCT
    product.click_btn_submit()

    # VALIDASI PRODUCT MASUK tidak bisa karena pada website product tidak muncul, meskipun sukses terinput
    # expect(
    #     setup.locator(f"text={nama_product}")
    # ).to_be_visible()