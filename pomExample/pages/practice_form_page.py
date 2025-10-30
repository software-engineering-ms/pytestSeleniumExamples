# pages/practice_form_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class PracticeFormPage(BasePage):
    # Locators
    USERNAME_INPUT = (By.ID, "username")
    CHECKBOX_A = (By.ID, "optionA")
    CHECKBOX_B = (By.ID, "optionB")
    RADIO_CHOICE_1 = (By.ID, "choice1")
    RADIO_CHOICE_2 = (By.ID, "choice2")
    RADIO_CHOICE_3 = (By.ID, "choice3")
    COUNTRY_DROPDOWN = (By.ID, "country")
    SUBMIT_BUTTON = (By.ID, "submitBtn")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "file:///C:/PATHTOFILE/selenium-practice-form.html"

    def open(self):
        """Navigate to the practice form page"""
        self.driver.get(self.url)

    def enter_username(self, username):
        """Enter text in the username field"""
        self.enter_text(self.USERNAME_INPUT, username)

    def select_checkbox_a(self):
        """Select checkbox A"""
        self.click(self.CHECKBOX_A)

    def select_checkbox_b(self):
        """Select checkbox B"""
        self.click(self.CHECKBOX_B)

    def is_checkbox_a_selected(self):
        """Check if checkbox A is selected"""
        return self.is_selected(self.CHECKBOX_A)

    def is_checkbox_b_selected(self):
        """Check if checkbox B is selected"""
        return self.is_selected(self.CHECKBOX_B)

    def select_radio_choice(self, choice_number):
        """Select a radio button by choice number (1, 2, or 3)"""
        if choice_number == 1:
            self.click(self.RADIO_CHOICE_1)
        elif choice_number == 2:
            self.click(self.RADIO_CHOICE_2)
        elif choice_number == 3:
            self.click(self.RADIO_CHOICE_3)

    def is_radio_choice_selected(self, choice_number):
        """Check if a specific radio button is selected"""
        if choice_number == 1:
            return self.is_selected(self.RADIO_CHOICE_1)
        elif choice_number == 2:
            return self.is_selected(self.RADIO_CHOICE_2)
        elif choice_number == 3:
            return self.is_selected(self.RADIO_CHOICE_3)

    def select_country(self, country_value):
        """Select country from dropdown by value"""
        dropdown_element = self.find_element(self.COUNTRY_DROPDOWN)
        dropdown = Select(dropdown_element)
        dropdown.select_by_value(country_value)

    def get_selected_country(self):
        """Get the currently selected country value"""
        dropdown_element = self.find_element(self.COUNTRY_DROPDOWN)
        dropdown = Select(dropdown_element)
        return dropdown.first_selected_option.get_attribute("value")

    def get_selected_country_text(self):
        """Get the currently selected country text"""
        dropdown_element = self.find_element(self.COUNTRY_DROPDOWN)
        dropdown = Select(dropdown_element)
        return dropdown.first_selected_option.text

    def click_submit(self):
        """Click the submit button"""
        self.click(self.SUBMIT_BUTTON)

    def get_username_value(self):
        """Get the current value in username field"""
        return self.get_attribute(self.USERNAME_INPUT, "value")