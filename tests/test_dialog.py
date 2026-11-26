from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_modal_dialog(open_page, click, wait):
    open_page("/modal-dialogs")
    click((By.ID, "showSmallModal"))

    modal_title = wait.until(EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-sm")))
    assert modal_title.text == "Small Modal"

    click((By.ID, "closeSmallModal"))
    wait.until(EC.invisibility_of_element_located((By.ID, "example-modal-sizes-title-sm")))
