# conftest.py
import os

import pytest
from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

BASE_URL = "https://demoqa.com"
DEFAULT_TIMEOUT = 10

# DemoQA shows ad banners / a fixed footer that often cover buttons and cause
# "element click intercepted" errors. We hide them after each page load.
_HIDE_ADS_JS = """
['#fixedban', 'footer', 'iframe[id^="google_ads"]', '.adsbygoogle'].forEach(function (sel) {
    document.querySelectorAll(sel).forEach(function (el) { el.style.display = 'none'; });
});
"""


@pytest.fixture
def driver():
    """Chrome driver. Run headless with:  HEADLESS=1 pytest"""
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    options.page_load_strategy = "eager"  # don't wait for ads/trackers to finish loading
    if os.getenv("HEADLESS", "0") == "1":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    drv = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    yield drv
    drv.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, DEFAULT_TIMEOUT)


@pytest.fixture
def open_page(driver):
    """open_page('/checkbox') -> loads the page and hides ad overlays."""
    def _open(path=""):
        driver.get(BASE_URL + path)
        driver.execute_script(_HIDE_ADS_JS)
    return _open


@pytest.fixture
def click(driver, wait):
    """click(locator) -> waits, scrolls into view and clicks (JS fallback if intercepted)."""
    def _click(locator):
        element = wait.until(EC.presence_of_element_located(locator))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            driver.execute_script("arguments[0].click();", element)
        return element
    return _click


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot into reports/ whenever a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv:
            os.makedirs("reports", exist_ok=True)
            drv.save_screenshot(os.path.join("reports", f"{item.name}.png"))
