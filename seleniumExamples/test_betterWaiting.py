import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_webelement_Interaction():
    # ChromeDriver starten
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    driver.get("file:///C:/PATHTOFILE/selenium-practice-form.html")

    # 1. Fill out the text field
    name_input = wait.until(EC.visibility_of_element_located((By.ID, "username")))
    name_input.send_keys("John Doe")

    # 2. Select checkboxes (both A and B)
    checkbox_a = wait.until(EC.element_to_be_clickable((By.ID, "optionA")))
    checkbox_a.click()

    checkbox_b = wait.until(EC.element_to_be_clickable((By.ID, "optionB")))
    checkbox_b.click()

    # 3. Verify checkboxes are selected
    assert checkbox_a.is_selected(), "Checkbox A should be selected"
    assert checkbox_b.is_selected(), "Checkbox B should be selected"

    # 4. Select a radio button (Choice 2)
    radio_button = wait.until(EC.element_to_be_clickable((By.ID, "choice2")))
    radio_button.click()

    # 5. Verify radio button is selected
    assert radio_button.is_selected(), "Radio button Choice 2 should be selected"

    # 6. Select from dropdown
    dropdown_element = wait.until(EC.presence_of_element_located((By.ID, "country")))
    dropdown = Select(dropdown_element)
    dropdown.select_by_value("germany")

    # 7. Verify dropdown selection
    selected_option = dropdown.first_selected_option
    assert selected_option.get_attribute("value") == "germany", "Germany should be selected"
    assert selected_option.text == "Germany", "Dropdown text should be Germany"

    # 8. Click the submit button
    submit_button = wait.until(EC.element_to_be_clickable((By.ID, "submitBtn")))
    submit_button.click()

    # 9. Handle the confirmation dialog
    wait.until(EC.alert_is_present())
    alert = Alert(driver)
    assert alert.text == "Do you want to continue?", "Confirmation dialog text mismatch"

    # 10. Accept the confirmation (click Yes)
    alert.accept()

    # 11. Handle the success alert
    wait.until(EC.alert_is_present())
    alert = Alert(driver)
    assert alert.text == "Form submitted successfully!", "Success message mismatch"

    # 12. Accept the success alert
    alert.accept()

    # 13. Verify all form values are still present
    name_input = wait.until(EC.presence_of_element_located((By.ID, "username")))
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