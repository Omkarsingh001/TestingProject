from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


def test_datepicker(open_page, wait, driver):
    open_page("/date-picker")
    date_input = driver.find_element(By.ID, "datePickerMonthYearInput")

    # .clear() is unreliable on this React input, so select-all and overwrite
    date_input.send_keys(Keys.CONTROL, "a")
    date_input.send_keys("08/25/2025")
    date_input.send_keys(Keys.ENTER)

    wait.until(lambda d: date_input.get_attribute("value") == "08/25/2025")
    assert date_input.get_attribute("value") == "08/25/2025"
