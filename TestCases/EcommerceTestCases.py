import pytest
from selenium.webdriver.common.by import By
from webdriver_manager.core import driver

from PageObjects.Locators import LoginPageLocators


@pytest.mark.usefixtures("Initialize_Browser")
class TestCases:

    def test_vegetables(self):
        veg = driver.find_elements(LoginPageLocators.LOGIN_BUTTON)
        for item in veg:
            print(item.text)
        print("Testing Sample")

    def test_two(self):
        print("Testing Sample Two")