from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

def test_google_search():
    # ChromeDriver starten
    driver = webdriver.Chrome()  # ggf. Pfad angeben: webdriver.Chrome(executable_path="pfad/zum/chromedriver")
    driver.get("https://www.google.com")

    sleep(10)

    # Suche ausführen
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("pytest selenium")
    search_box.submit()

    sleep(10)

    assert "pytest" in driver.page_source

    driver.quit()