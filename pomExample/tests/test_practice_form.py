# tests/test_practice_form.py
from time import sleep
from selenium.webdriver.common.alert import Alert


def test_complete_form_interaction(practice_form_page, driver):
    """Test all form interactions using Page Object Model"""

    # 1. Open the page
    practice_form_page.open()
    sleep(1)

    # 2. Fill out the username
    practice_form_page.enter_username("John Doe")
    sleep(1)

    # 3. Select both checkboxes
    practice_form_page.select_checkbox_a()
    sleep(0.5)
    practice_form_page.select_checkbox_b()
    sleep(1)

    # 4. Verify checkboxes are selected
    assert practice_form_page.is_checkbox_a_selected(), "Checkbox A should be selected"
    assert practice_form_page.is_checkbox_b_selected(), "Checkbox B should be selected"
    sleep(1)

    # 5. Select radio button (Choice 2)
    practice_form_page.select_radio_choice(2)
    sleep(1)

    # 6. Verify radio button is selected
    assert practice_form_page.is_radio_choice_selected(2), "Radio Choice 2 should be selected"
    sleep(1)

    # 7. Select country from dropdown
    practice_form_page.select_country("germany")
    sleep(1)

    # 8. Verify dropdown selection
    assert practice_form_page.get_selected_country() == "germany", "Germany should be selected"
    assert practice_form_page.get_selected_country_text() == "Germany", "Dropdown text should be Germany"
    sleep(1)

    # 9. Submit the form
    practice_form_page.click_submit()
    sleep(1)

    # 10. Handle confirmation alert
    alert = Alert(driver)
    assert alert.text == "Do you want to continue?", "Confirmation dialog text mismatch"
    sleep(1)
    alert.accept()
    sleep(1)

    # 11. Handle success alert
    alert = Alert(driver)
    assert alert.text == "Form submitted successfully!", "Success message mismatch"
    sleep(1)
    alert.accept()
    sleep(1)

    # 12. Verify all form values are still present
    assert practice_form_page.get_username_value() == "John Doe", "Username value check"
    assert practice_form_page.is_checkbox_a_selected(), "Checkbox A should still be selected"
    assert practice_form_page.is_checkbox_b_selected(), "Checkbox B should still be selected"
    assert practice_form_page.is_radio_choice_selected(2), "Radio button should still be selected"
    assert practice_form_page.get_selected_country() == "germany", "Dropdown should still be Germany"


def test_username_only(practice_form_page):
    """Test entering only username - example of a simpler test"""
    practice_form_page.open()
    practice_form_page.enter_username("Jane Smith")

    assert practice_form_page.get_username_value() == "Jane Smith", "Username should be Jane Smith"


def test_checkbox_selection(practice_form_page):
    """Test checkbox selection independently"""
    practice_form_page.open()

    # Initially not selected
    assert not practice_form_page.is_checkbox_a_selected(), "Checkbox A should not be selected initially"

    # Select and verify
    practice_form_page.select_checkbox_a()
    assert practice_form_page.is_checkbox_a_selected(), "Checkbox A should be selected"