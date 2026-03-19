"""
Test Cases for Login Functionality
"""
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time


class TestLogin:

    @pytest.fixture()
    def setup(self):
        """Setup browser before each test"""
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.get("https://automationexercise.com/")
        yield
        self.driver.quit()

    def test_login_valid_credentials(self, setup):
        """Test login with valid credentials"""
        # Click on Signup/Login link
        self.driver.find_element(By.LINK_TEXT, "Signup / Login").click()

        # Wait for login form
        wait = WebDriverWait(self.driver, 10)
        email_field = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@data-qa='login-email']"))
        )

        # Enter login credentials
        email_field.send_keys("testuser@example.com")
        self.driver.find_element(By.XPATH, "//input[@data-qa='login-password']").send_keys("Test@123")

        # Click login button
        self.driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()

        time.sleep(2)

        # Verify login successful
        # (Adjust based on actual success indicator)
        assert "Logged in" in self.driver.page_source or "Logout" in self.driver.page_source

    def test_login_invalid_credentials(self, setup):
        """Test login with invalid credentials"""
        self.driver.find_element(By.LINK_TEXT, "Signup / Login").click()

        wait = WebDriverWait(self.driver, 10)
        email_field = wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@data-qa='login-email']"))
        )

        # Enter invalid credentials
        email_field.send_keys("wrong@example.com")
        self.driver.find_element(By.XPATH, "//input[@data-qa='login-password']").send_keys("WrongPass")
        self.driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()

        time.sleep(2)

        # Verify error message
        assert "incorrect" in self.driver.page_source.lower()

    def test_login_empty_credentials(self, setup):
        """Test login with empty credentials"""
        self.driver.find_element(By.LINK_TEXT, "Signup / Login").click()

        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located((By.XPATH, "//button[@data-qa='login-button']")))

        # Click login without entering credentials
        self.driver.find_element(By.XPATH, "//button[@data-qa='login-button']").click()

        time.sleep(1)

        # Should still be on login page or show error
        assert "login" in self.driver.current_url.lower()