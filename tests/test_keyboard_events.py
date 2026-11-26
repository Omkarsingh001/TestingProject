from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

CHIP = (By.CSS_SELECTOR, ".auto-complete__multi-value__label")


def test_keyboard_event_input(open_page, wait, driver):
    open_page("/auto-complete")
    input_box = wait.until(EC.element_to_be_clickable((By.ID, "autoCompleteMultipleInput")))

    for colour in ("Red", "Green"):
        input_box.send_keys(colour)
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".auto-complete__option")))
        input_box.send_keys(Keys.ENTER)

    wait.until(lambda d: len(d.find_elements(*CHIP)) == 2)
    selected = [chip.text for chip in driver.find_elements(*CHIP)]
    assert selected == ["Red", "Green"]
