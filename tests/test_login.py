import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

EMAIL = "admin@localhost.com"
PASSWORD = "devopsterminal"

def open_login(driver, app_url):
    driver.get(app_url + "/index.php")

def submit_login(driver, email, password):
    driver.find_element(By.NAME, "email").clear()
    driver.find_element(By.NAME, "email").send_keys(email)
    driver.find_element(By.NAME, "password").clear()
    driver.find_element(By.NAME, "password").send_keys(password)
    driver.find_element(By.ID, "m_login_signin_submit").click()

def test_01_login_page_loads(driver, app_url):
    open_login(driver, app_url)
    assert driver.find_element(By.TAG_NAME, "body").is_displayed()

def test_02_page_title(driver, app_url):
    open_login(driver, app_url)
    assert "DevOps Lab Terminal" in driver.title

def test_03_sign_in_heading(driver, app_url):
    open_login(driver, app_url)
    assert driver.find_element(
        By.XPATH, "//*[normalize-space()='Sign In']"
    ).is_displayed()

def test_04_email_field_visible(driver, app_url):
    open_login(driver, app_url)
    assert driver.find_element(By.NAME, "email").is_displayed()

def test_05_password_field_visible(driver, app_url):
    open_login(driver, app_url)
    assert driver.find_element(By.NAME, "password").is_displayed()

def test_06_password_field_is_masked(driver, app_url):
    open_login(driver, app_url)
    field = driver.find_element(By.NAME, "password")
    assert field.get_attribute("type") == "password"

def test_07_email_field_has_email_type(driver, app_url):
    open_login(driver, app_url)
    field = driver.find_element(By.NAME, "email")
    assert field.get_attribute("type") == "email"

def test_08_login_form_uses_post(driver, app_url):
    open_login(driver, app_url)
    form = driver.find_element(By.NAME, "email").find_element(
        By.XPATH, "./ancestor::form"
    )
    assert form.get_attribute("method").lower() == "post"

def test_09_sign_in_button_visible(driver, app_url):
    open_login(driver, app_url)
    button = driver.find_element(By.ID, "m_login_signin_submit")
    assert button.is_displayed()
    assert button.is_enabled()

def test_10_valid_login_succeeds(driver, app_url):
    open_login(driver, app_url)
    submit_login(driver, EMAIL, PASSWORD)
    WebDriverWait(driver, 10).until(
        EC.url_contains("home.php")
    )
    assert "Logged in Successfully" in driver.page_source

def test_11_wrong_password_rejected(driver, app_url):
    open_login(driver, app_url)
    submit_login(driver, EMAIL, "wrong-password")
    assert "Incorrect email or password" in driver.page_source

def test_12_unknown_email_rejected(driver, app_url):
    open_login(driver, app_url)
    submit_login(driver, "unknown@example.com", PASSWORD)
    assert "Incorrect email or password" in driver.page_source

def test_13_empty_email_rejected(driver, app_url):
    open_login(driver, app_url)
    submit_login(driver, "", PASSWORD)
    assert "Incorrect email or password" in driver.page_source

def test_14_empty_password_rejected(driver, app_url):
    open_login(driver, app_url)
    submit_login(driver, EMAIL, "")
    assert "Incorrect email or password" in driver.page_source

def test_15_malformed_email_rejected(driver, app_url):
    open_login(driver, app_url)
    submit_login(driver, "not-an-email", PASSWORD)
    assert "Incorrect email or password" in driver.page_source
