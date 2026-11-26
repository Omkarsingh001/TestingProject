from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_droppable_element(open_page, wait, driver):
    open_page("/droppable")
    drag = wait.until(EC.visibility_of_element_located((By.ID, "draggable")))
    drop = driver.find_element(By.CSS_SELECTOR, "#simpleDropContainer #droppable")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", drag)

    ActionChains(driver).drag_and_drop(drag, drop).perform()

    wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, "#simpleDropContainer #droppable"), "Dropped!"))
    assert "Dropped!" in drop.text
