from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_radiobuttons(open_page, click, wait):
    open_page("/radio-button")
    click((By.XPATH, '//label[@for="yesRadio"]'))

    result = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "text-success")))
    assert result.text == "Yes"
