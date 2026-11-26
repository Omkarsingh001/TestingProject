from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_checkboxes(open_page, click, wait, driver):
    open_page("/checkbox")
    click((By.CLASS_NAME, "rct-collapse-btn"))   # expand the tree
    click((By.CLASS_NAME, "rct-checkbox"))       # tick "Home"

    result = wait.until(EC.visibility_of_element_located((By.ID, "result")))
    assert "You have selected" in result.text
    assert "home" in result.text.lower()
