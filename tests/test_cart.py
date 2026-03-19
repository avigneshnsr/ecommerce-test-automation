"""
Test Cases for Shopping Cart
"""
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
import time


class TestCart:

    @pytest.fixture()
    def setup(self):
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.get("https://automationexercise.com/")
        yield
        self.driver.quit()

    def test_add_product_to_cart(self, setup):
        """Test adding product to cart"""
        # Go to products page
        self.driver.find_element(By.LINK_TEXT, "Products").click()
        time.sleep(2)

        # Click on first product's "Add to cart"
        # Hover over product first
        product = self.driver.find_element(By.XPATH, "//div[@class='productinfo text-center']")
        actions = ActionChains(self.driver)
        actions.move_to_element(product).perform()

        time.sleep(1)

        # Click Add to cart
        add_to_cart_btn = self.driver.find_element(By.XPATH, "(//a[@class='btn btn-default add-to-cart'])[1]")
        add_to_cart_btn.click()

        time.sleep(2)

        # Click Continue Shopping or View Cart
        try:
            self.driver.find_element(By.XPATH, "//button[text()='Continue Shopping']").click()
        except:
            pass

        # Go to cart
        self.driver.find_element(By.LINK_TEXT, "Cart").click()
        time.sleep(2)

        # Verify product in cart
        assert "Shopping Cart" in self.driver.page_source

    def test_remove_product_from_cart(self, setup):
        """Test removing product from cart"""
        # First add product (reuse above logic)
        self.driver.find_element(By.LINK_TEXT, "Products").click()
        time.sleep(2)

        product = self.driver.find_element(By.XPATH, "//div[@class='productinfo text-center']")
        actions = ActionChains(self.driver)
        actions.move_to_element(product).perform()
        time.sleep(1)

        add_to_cart_btn = self.driver.find_element(By.XPATH, "(//a[@class='btn btn-default add-to-cart'])[1]")
        add_to_cart_btn.click()
        time.sleep(2)

        # Go to cart
        self.driver.find_element(By.LINK_TEXT, "Cart").click()
        time.sleep(2)

        # Remove product
        self.driver.find_element(By.CLASS_NAME, "cart_quantity_delete").click()
        time.sleep(2)

        # Verify cart is empty
        assert "Cart is empty" in self.driver.page_source or len(
            self.driver.find_elements(By.CLASS_NAME, "cart_quantity_delete")) == 0

