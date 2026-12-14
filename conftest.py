import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    remote_url = os.getenv(
        "SELENIUM_REMOTE_URL",
        "http://selenium:4444/wd/hub"
    )

    browser = webdriver.Remote(
        command_executor=remote_url,
        options=options
    )
    yield browser
    browser.quit()

@pytest.fixture
def app_url():
    return os.getenv("APP_URL", "http://devops-web")
