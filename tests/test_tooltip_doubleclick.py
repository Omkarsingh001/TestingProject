from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_tooltip_hover(open_page, wait, driver):
    open_page("/tool-tips")
    button = wait.until(EC.visibility_of_element_located((By.ID, "toolTipButton")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)

    ActionChains(driver).move_to_element(button).perform()

    tooltip = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "tooltip-inner")))
    assert tooltip.text == "You hovered over the Button"


def test_double_click(open_page, wait, driver):
    open_page("/buttons")
    button = wait.until(EC.element_to_be_clickable((By.ID, "doubleClickBtn")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)

    ActionChains(driver).double_click(button).perform()

    message = wait.until(EC.visibility_of_element_located((By.ID, "doubleClickMessage")))
    assert "You have done a double click" in message.text
