from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC


def test_slider_movement(open_page, wait, driver):
    open_page("/slider")
    slider = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "input.range-slider")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", slider)

    start = int(slider.get_attribute("value"))   # defaults to 25

    # Arrow keys move a range input one step at a time - far more reliable than dragging
    slider.send_keys(Keys.ARROW_RIGHT * 10)

    value_box = driver.find_element(By.ID, "sliderValue")
    wait.until(lambda d: int(value_box.get_attribute("value")) == start + 10)
    assert int(value_box.get_attribute("value")) == start + 10
