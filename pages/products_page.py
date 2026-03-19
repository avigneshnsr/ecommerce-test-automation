"""
Products Page Object
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductsPage(BasePage):
    # Locators
    PRODUCTS_LINK = (By.LINK_TEXT, "Products")
    SEARCH_BOX = (By.ID, "search_product")
    SEARCH_BUTTON = (By.ID, "submit_search")
    SEARCHED_PRODUCTS_TITLE = (By.XPATH, "//h2[text()='Searched Products']")
    FIRST_ADD_TO_CART = (By.XPATH, "(//a[@class='btn btn-default add-to-cart'])[1]")
    CONTINUE_SHOPPING = (By.XPATH, "//button[text()='Continue Shopping']")
    VIEW_CART_MODAL = (By.XPATH, "//u[text()='View Cart']")

    def __init__(self, driver):
        super().__init__(driver)

    def go_to_products_page(self):
        """Navigate to products page"""
        self.click_element(self.PRODUCTS_LINK)

    def search_product(self, product_name):
        """Search for a product"""
        self.enter_text(self.SEARCH_BOX, product_name)
        self.click_element(self.SEARCH_BUTTON)

    def is_search_results_displayed(self):
        """Check if search results are shown"""
        return self.is_element_present(self.SEARCHED_PRODUCTS_TITLE)

    def add_first_product_to_cart(self):
        """Add first product to cart"""
        self.click_element(self.FIRST_ADD_TO_CART)

    def click_continue_shopping(self):
        """Click continue shopping button"""
        try:
            self.click_element(self.CONTINUE_SHOPPING)
        except:
            pass
