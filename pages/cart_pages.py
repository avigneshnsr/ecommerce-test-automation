"""
Cart Page Object
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    # Locators
    CART_LINK = (By.LINK_TEXT, "Cart")
    CART_ITEMS = (By.CLASS_NAME, "cart_description")
    DELETE_BUTTON = (By.CLASS_NAME, "cart_quantity_delete")
    EMPTY_CART_MESSAGE = (By.XPATH, "//b[contains(text(),'Cart is empty')]")
    PROCEED_CHECKOUT = (By.LINK_TEXT, "Proceed To Checkout")

    def __init__(self, driver):
        super().__init__(driver)

    def go_to_cart(self):
        """Navigate to cart page"""
        self.click_element(self.CART_LINK)

    def get_cart_items_count(self):
        """Get number of items in cart"""
        try:
            items = self.driver.find_elements(*self.CART_ITEMS)
            return len(items)
        except:
            return 0

    def remove_first_product(self):
        """Remove first product from cart"""
        self.click_element(self.DELETE_BUTTON)

    def is_cart_empty(self):
        """Check if cart is empty"""
        return self.get_cart_items_count() == 0 or self.is_element_present(self.EMPTY_CART_MESSAGE)

    def click_proceed_to_checkout(self):
        """Click proceed to checkout button"""
        self.click_element(self.PROCEED_CHECKOUT)
