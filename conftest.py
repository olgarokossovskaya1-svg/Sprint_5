import pytest
from selenium import webdriver
import urls


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(urls.BASE_URL)

    yield driver

    driver.quit()