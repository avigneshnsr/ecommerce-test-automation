"""
Login Page Object
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    # Locators
    SIGNUP_LOGIN_LINK = (By.LINK_TEXT, "Signup / Login")
    LOGIN_EMAIL = (By.XPATH, "//input[@data-qa='login-email']")
    LOGIN_PASSWORD = (By.XPATH, "//input[@data-qa='login-password']")
    LOGIN_BUTTON = (By.XPATH, "//button[@data-qa='login-button']")
    LOGOUT_LINK = (By.LINK_TEXT, "Logout")
    ERROR_MESSAGE = (By.XPATH, "//p[contains(text(),'incorrect')]")

    def __init__(self, driver):
        super().__init__(driver)

    def click_signup_login(self):
        """Click on Signup/Login link"""
        self.click_element(self.SIGNUP_LOGIN_LINK)

    def enter_email(self, email):
        """Enter email in login form"""
        self.enter_text(self.LOGIN_EMAIL, email)

    def enter_password(self, password):
        """Enter password in login form"""
        self.enter_text(self.LOGIN_PASSWORD, password)

    def click_login_button(self):
        """Click login button"""
        self.click_element(self.LOGIN_BUTTON)

    def login(self, email, password):
        """Complete login process"""
        self.click_signup_login()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

    def is_logged_in(self):
        """Check if user is logged in"""
        return self.is_element_present(self.LOGOUT_LINK)

    def is_error_displayed(self):
        """Check if error message is displayed"""
        return self.is_element_present(self.ERROR_MESSAGE)
