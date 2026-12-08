import os
import pytest
from pathlib import Path
from selenium import webdriver

BASE_URL = "https://www.saucedemo.com/"


@pytest.fixture
def driver():
    browser = os.getenv("BROWSER", "edge").lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if os.getenv("CI") == "true":
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)

    else:
        options = webdriver.EdgeOptions()
        if os.getenv("CI") == "true":
            options.add_argument("--headless=new")
        driver = webdriver.Edge(options=options)

    driver.maximize_window()
    driver.implicitly_wait(2)
    driver.get(BASE_URL)

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture(autouse=True)
def capture_failure(driver, request):
    yield

    if getattr(request.node, "rep_call", None) and request.node.rep_call.failed:
        Path("reports/screenshots").mkdir(parents=True, exist_ok=True)
        driver.save_screenshot(
            f"reports/screenshots/{request.node.name}.png"
        )
