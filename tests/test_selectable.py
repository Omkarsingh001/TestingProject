from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_selectable_list(open_page, click, wait, driver):
    open_page("/selectable")
    click((By.ID, "demo-tab-list"))

    items = driver.find_elements(By.CSS_SELECTOR, "#verticalListContainer li")
    assert len(items) == 4

    click((By.XPATH, '//ul[@id="verticalListContainer"]/li[1]'))
    wait.until(lambda d: "active" in items[0].get_attribute("class"))
    assert "active" in items[0].get_attribute("class")

    # clicking again toggles the selection off
    click((By.XPATH, '//ul[@id="verticalListContainer"]/li[1]'))
    wait.until(lambda d: "active" not in items[0].get_attribute("class"))


def test_selectable_grid(open_page, click, wait, driver):
    open_page("/selectable")
    click((By.ID, "demo-tab-grid"))

    wait.until(EC.visibility_of_element_located((By.ID, "gridContainer")))
    first_cell = click((By.XPATH, '//div[@id="gridContainer"]//li[1]'))

    wait.until(lambda d: "active" in first_cell.get_attribute("class"))
    assert "active" in first_cell.get_attribute("class")
