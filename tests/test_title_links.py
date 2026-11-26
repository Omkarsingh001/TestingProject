import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


def test_homepage_title(open_page, driver):
    open_page("/")
    assert "DEMOQA" in driver.title.upper()


@pytest.mark.parametrize("card, url_part", [
    ("Elements", "elements"),
    ("Forms", "forms"),
    ("Alerts, Frame & Windows", "alertsWindows"),
    ("Widgets", "widgets"),
    ("Interactions", "interaction"),
    ("Book Store Application", "books"),
])
def test_home_cards_navigation(open_page, click, wait, card, url_part):
    open_page("/")
    click((By.XPATH, f'//h5[text()="{card}"]'))
    wait.until(EC.url_contains(url_part))


def test_sidebar_link_resizable(open_page, click, wait):
    open_page("/")
    click((By.XPATH, '//h5[text()="Interactions"]'))
    click((By.XPATH, '//span[text()="Resizable"]'))
    wait.until(EC.url_contains("resizable"))


def test_sidebar_link_tooltip(open_page, click, wait):
    open_page("/")
    click((By.XPATH, '//h5[text()="Widgets"]'))
    click((By.XPATH, '//span[text()="Tool Tips"]'))
    wait.until(EC.url_contains("tool-tips"))
