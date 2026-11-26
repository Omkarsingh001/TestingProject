from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_resizable_element(open_page, wait, driver):
    open_page("/resizable")

    box = wait.until(EC.visibility_of_element_located((By.ID, "resizableBoxWithRestriction")))
    handle = box.find_element(By.CSS_SELECTOR, "span.react-resizable-handle")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", box)

    start_w, start_h = box.size["width"], box.size["height"]

    ActionChains(driver).click_and_hold(handle).move_by_offset(100, 50).release().perform()

    wait.until(lambda d: box.size["width"] > start_w)
    assert box.size["width"] > start_w
    assert box.size["height"] > start_h
