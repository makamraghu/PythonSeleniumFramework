import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from Utilities.ReadJson import test_list


@pytest.fixture(scope="class", params=test_list)
def Initialize_Browser(request):
    testlist_data = request.param

    if testlist_data["Browser"] == "Chrome":
        options = Options()
        driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options)

    elif testlist_data["Browser"] == "Firefox":
        options = Options()
        driver = webdriver.Firefox(
        service=Service(GeckoDriverManager().install()),
        options=options
        )
    else:
        raise ValueError("Unsupported browser specified in test data")

    driver.get(testlist_data["url"])
    driver.implicitly_wait(10)
    driver.maximize_window()
    time.sleep(5)
    print("Browser instance has been set up")
    yield
    print("Browser instance has been destroyed")

