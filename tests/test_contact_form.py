from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_submit_contact_form(open_page, click, wait, driver):
    open_page("/text-box")

    driver.find_element(By.ID, "userName").send_keys("John Doe")
    driver.find_element(By.ID, "userEmail").send_keys("john@example.com")
    driver.find_element(By.ID, "currentAddress").send_keys("123 Street Name")
    driver.find_element(By.ID, "permanentAddress").send_keys("456 Another St")

    click((By.ID, "submit"))

    output_name = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#output #name"))).text
    output_email = driver.find_element(By.CSS_SELECTOR, "#output #email").text

    assert "John Doe" in output_name
    assert "john@example.com" in output_email
