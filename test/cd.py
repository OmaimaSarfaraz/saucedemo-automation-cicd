from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"

def login(driver, username, password):
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()

def test_TC01_open_website(driver):
    assert driver.current_url == BASE_URL
    print("TC-01 PASS: Login page opened")

def test_TC02_valid_login(driver):
    login(driver, "standard_user", "secret_sauce")
    assert "inventory" in driver.current_url

    print("TC-02 PASS: Valid login successful")

def test_TC03_invalid_login(driver):
    login(driver, "invalid_user", "wrong_password")
    assert "not match" in driver.find_element(
    By.CSS_SELECTOR, "[data-test='error']").text
    print("TC-03 PASS: Invalid login rejected")

def test_TC04_verify_products(driver):
    login(driver, "standard_user", "secret_sauce")
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(products) > 0
    print("TC-04 PASS: Products displayed")

def test_TC05_add_product_to_cart(driver):
    login(driver, "standard_user", "secret_sauce")
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    assert driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text == "1"
    print("TC-05 PASS: Product added to cart")