
import pytest
import csv
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage
import time

def read_test_data():
    """
Read
test
data
from CSV

"""
    data = []
    with open('testdata/login_data.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append((row['email'].strip(), row['password'].strip(), row['expected_result']))
    return data

class TestLoginDDT:

    @pytest.fixture()
    def setup(self):
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.maximize_window()
        self.driver.get("https://automationexercise.com/")
        self.login_page = LoginPage(self.driver)
        yield
        self.driver.quit()

    @pytest.mark.parametrize("email,password,expected", read_test_data())
    def test_login_multiple_data(self, setup, email, password, expected):
        """
Test
login
with multiple sets of data"""
        self.login_page.login(email, password)
        time.sleep(2)

        if expected == "pass":
            assert self.login_page.is_logged_in()
        else:
            assert self.login_page.is_error_displayed() or not self.login_page.is_logged_in()
