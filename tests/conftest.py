from playwright.sync_api import sync_playwright
from pytest import fixture
import pytest
from pages.login import Login


@pytest.fixture
def page():
   with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto('https://test.kelasotomesyen.com')

        yield page

        browser.close()

#Coba
@pytest.fixture
def setup():
   with sync_playwright() as p:
      browser = p.chromium.launch(headless=False)
      setup = browser.new_page()
      setup.goto('https://test.kelasotomesyen.com')

      login = Login(setup)
      login.login(
         username="uno.testing3@gmail.com",
         password="1234567890"
      )

      yield setup

      browser.close()
