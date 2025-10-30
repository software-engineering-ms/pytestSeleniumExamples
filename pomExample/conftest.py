import pytest
from selenium import webdriver

@pytest.fixture(scope="function")
def driver():
    """Initialize and tear down browser"""
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def practice_form_page(driver):
    """Fixture to initialize practice form page"""
    from pages.practice_form_page import PracticeFormPage
    return PracticeFormPage(driver)