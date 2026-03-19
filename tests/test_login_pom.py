"""
Login Tests using Page Object Model
"""
import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage
import time


class TestLoginPOM:

    @pytest.fixture()
    def setup(self):
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.get("https://automationexercise.com/")
        self.login_page = LoginPage(self.driver)
        yield
        self.driver.quit()

    def test_login_valid(self, setup):
        """Test login with valid credentials using POM"""
        self.login_page.login("testuser@example.com", "Test@123")
        time.sleep(2)
        assert self.login_page.is_logged_in()

    def test_login_invalid(self, setup):
        """Test login with invalid credentials using POM"""
        self.login_page.login("wrong@example.com", "WrongPass")
        time.sleep(2)
        assert self.login_page.is_error_displayed()
