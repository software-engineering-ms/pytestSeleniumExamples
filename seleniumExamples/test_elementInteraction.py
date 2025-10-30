from time import sleep

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.support.ui import Select


def test_webelement_Interaction():
    # ChromeDriver starten
    driver = webdriver.Chrome()
    driver.get("file:///C:/PATHTOFILE/selenium-practice-form.html")

    sleep(1)

    # 1. Fill out the text field
    name_input = driver.find_element(By.ID, "username")
    name_input.send_keys("John Doe")

    sleep(1)

    # 2. Select checkboxes (both A and B)
    checkbox_a = driver.find_element(By.ID, "optionA")
    checkbox_a.click()

    sleep(0.5)

    checkbox_b = driver.find_element(By.ID, "optionB")
    checkbox_b.click()

    sleep(1)

    # 3. Verify checkboxes are selected
    assert checkbox_a.is_selected(), "Checkbox A should be selected"
    assert checkbox_b.is_selected(), "Checkbox B should be selected"

    sleep(1)

    # 4. Select a radio button (Choice 2)
    radio_button = driver.find_element(By.ID, "choice2")
    radio_button.click()

    sleep(1)

    # 5. Verify radio button is selected
    assert radio_button.is_selected(), "Radio button Choice 2 should be selected"

    sleep(1)

    # 6. Select from dropdown
    dropdown = Select(driver.find_element(By.ID, "country"))
    dropdown.select_by_value("germany")  # Can also use: select_by_visible_text("Germany") or select_by_index(3)

    sleep(1)

    # 7. Verify dropdown selection
    selected_option = dropdown.first_selected_option
    assert selected_option.get_attribute("value") == "germany", "Germany should be selected"
    assert selected_option.text == "Germany", "Dropdown text should be Germany"

    sleep(1)

    # 8. Click the submit button
    submit_button = driver.find_element(By.ID, "submitBtn")
    submit_button.click()

    sleep(1)

    # 9. Handle the confirmation dialog
    alert = Alert(driver)
    assert alert.text == "Do you want to continue?", "Confirmation dialog text mismatch"

    sleep(1)

    # 10. Accept the confirmation (click Yes)
    alert.accept()

    sleep(1)

    # 11. Handle the success alert
    alert = Alert(driver)
    assert alert.text == "Form submitted successfully!", "Success message mismatch"

    sleep(1)

    # 12. Accept the success alert
    alert.accept()

    sleep(1)

    # 13. Verify all form values are still present
    name_input = driver.find_element(By.ID, "username")
    assert name_input.get_attribute("value") == "John Doe", "Username value check"

    # Verify checkboxes still selected
    assert checkbox_a.is_selected(), "Checkbox A should still be selected"
    assert checkbox_b.is_selected(), "Checkbox B should still be selected"

    # Verify radio button still selected
    assert radio_button.is_selected(), "Radio button should still be selected"

    # Verify dropdown still selected
    dropdown = Select(driver.find_element(By.ID, "country"))
    assert dropdown.first_selected_option.get_attribute("value") == "germany", "Dropdown should still be Germany"

    driver.quit()