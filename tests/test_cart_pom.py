"""
Cart Tests using Page Object Model
"""
import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.products_page import ProductsPage
from pages.cart_pages import CartPage
import time


class TestCartPOM:

    @pytest.fixture()
    def setup(self):
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.get("https://automationexercise.com/")
        self.products_page = ProductsPage(self.driver)
        self.cart_page = CartPage(self.driver)
        yield
        self.driver.quit()

    def test_add_to_cart(self, setup):
        """Test adding product to cart using POM"""
        self.products_page.go_to_products_page()
        time.sleep(2)

        self.products_page.add_first_product_to_cart()
        time.sleep(2)

        self.products_page.click_continue_shopping()
        time.sleep(1)

        self.cart_page.go_to_cart()
        time.sleep(2)

        assert self.cart_page.get_cart_items_count() > 0

    def test_remove_from_cart(self, setup):
        """Test removing product from cart using POM"""
        # Add product first
        self.products_page.go_to_products_page()
        time.sleep(2)
        self.products_page.add_first_product_to_cart()
        time.sleep(2)

        # Go to cart and remove
        self.cart_page.go_to_cart()
        time.sleep(2)

        self.cart_page.remove_first_product()
        time.sleep(2)

        assert self.cart_page.is_cart_empty()
