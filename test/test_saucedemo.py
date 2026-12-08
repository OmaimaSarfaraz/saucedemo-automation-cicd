from decimal import Decimal
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


USERNAME = "standard_user"
PASSWORD = "secret_sauce"
PRODUCT = "Sauce Labs Backpack"


def login(driver, username=USERNAME, password=PASSWORD):
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def wait_for(driver, locator):
    return WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(locator)
    )


def add_product(driver, name=PRODUCT):
    item = driver.find_element(
        By.XPATH,
        f"//div[@class='inventory_item'][.//div[text()='{name}']]"
    )
    item.find_element(By.TAG_NAME, "button").click()


def open_cart(driver):
   driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()


def checkout_details(driver):
    driver.find_element(By.ID, "first-name").send_keys("Omaima")
    driver.find_element(By.ID, "last-name").send_keys("Sarfaraz")
    driver.find_element(By.ID, "postal-code").send_keys("75000")
    driver.find_element(By.ID, "continue").click()


def price_value(text):
    return Decimal(text.replace("$", ""))


def test_TC01_valid_login(driver):
    login(driver)
    assert wait_for(driver, (By.CLASS_NAME, "inventory_list")).is_displayed()


def test_TC02_invalid_password(driver):
    login(driver, USERNAME, "wrong_password")
    error = wait_for(driver, (By.CLASS_NAME, "error-message-container"))
    assert "Username and password do not match" in error.text
    assert driver.find_element(By.ID, "login-button").is_displayed()


def test_TC03_add_product_to_cart(driver):
    login(driver)
    add_product(driver)
    open_cart(driver)

    item = wait_for(driver, (By.CLASS_NAME, "cart_item"))
    assert PRODUCT in item.text
    assert item.find_element(By.CLASS_NAME, "cart_quantity").text == "1"


def test_TC04_remove_product(driver):
    login(driver)
    add_product(driver)
    driver.find_element(
        By.XPATH,
        f"//div[@class='inventory_item'][.//div[text()='{PRODUCT}']]//button"
    ).click()

    assert driver.find_elements(By.CLASS_NAME, "shopping_cart_badge") == []


def test_TC05_checkout_missing_information(driver):
    login(driver)
    add_product(driver)
    open_cart(driver)
    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "continue").click()

    error = wait_for(driver, (By.CLASS_NAME, "error-message-container"))
    assert "First Name is required" in error.text
    assert "checkout-step-one" in driver.current_url

def test_TC06_valid_checkout(driver):
    login(driver)
    add_product(driver)
    open_cart(driver)
    driver.find_element(By.ID, "checkout").click()
    checkout_details(driver)
    driver.find_element(By.ID, "finish").click()

    confirmation = wait_for(driver, (By.CLASS_NAME, "complete-header"))
    assert "Thank you for your order" in confirmation.text

def test_TC07_locked_out_user(driver):
    login(driver, "locked_out_user", PASSWORD)

    error = wait_for(driver, (By.CLASS_NAME, "error-message-container"))
    assert "locked out" in error.text.lower()
    assert driver.find_element(By.ID, "login-button").is_displayed()

def test_TC08_logout(driver):
    login(driver)
    wait_for(driver, (By.CLASS_NAME, "inventory_list"))

    driver.find_element(By.ID, "react-burger-menu-btn").click()
    logout = wait_for(driver, (By.ID, "logout_sidebar_link"))
    logout.click()

    assert wait_for(driver, (By.ID, "login-button")).is_displayed()

def test_TC09_product_details(driver):
    login(driver)

    item = driver.find_element(
        By.XPATH,
        f"//div[@class='inventory_item'][.//div[text()='{PRODUCT}']]"
    )
    listing_price = item.find_element(
        By.CLASS_NAME, "inventory_item_price"
    ).text

    item.find_element(By.CLASS_NAME, "inventory_item_name").click()

    detail_name = wait_for(driver, (By.CLASS_NAME, "inventory_details_name"))
    detail_price = driver.find_element(
        By.CLASS_NAME, "inventory_details_price"
    )

    assert detail_name.text == PRODUCT
    assert detail_price.text == listing_price

def test_TC10_sort_price_low_to_high(driver):
    login(driver)

    Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value("lohi")

    prices = [
        price_value(element.text)
        for element in driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    ]

    assert prices == sorted(prices)

def test_TC11_sort_name_z_to_a(driver):
    login(driver)

    Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value("za")

    names = [
        element.text
        for element in driver.find_elements(By.CLASS_NAME, "inventory_item_name")
    ]

    assert names == sorted(names, reverse=True)

def test_TC12_add_two_products(driver):
    login(driver)
    add_product(driver, "Sauce Labs Backpack")
    add_product(driver, "Sauce Labs Bike Light")

    badge = wait_for(driver, (By.CLASS_NAME, "shopping_cart_badge"))
    assert badge.text == "2"

    open_cart(driver)
    cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")

    assert len(cart_items) == 2
    cart_text = driver.find_element(By.CLASS_NAME, "cart_list").text
    assert "Sauce Labs Backpack" in cart_text
    assert "Sauce Labs Bike Light" in cart_text

def test_TC13_continue_shopping(driver):
    login(driver)
    add_product(driver)
    open_cart(driver)

    driver.find_element(By.ID, "continue-shopping").click()

    assert wait_for(driver, (By.CLASS_NAME, "inventory_list")).is_displayed()
    assert driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text == "1"

def test_TC14_checkout_price_calculation(driver):
    login(driver)
    add_product(driver, "Sauce Labs Backpack")
    add_product(driver, "Sauce Labs Bike Light")
    open_cart(driver)
    driver.find_element(By.ID, "checkout").click()
    checkout_details(driver)

    subtotal_text = wait_for(
        driver, (By.CLASS_NAME, "summary_subtotal_label")
    ).text
    tax_text = driver.find_element(
        By.CLASS_NAME, "summary_tax_label"
    ).text
    total_text = driver.find_element(
        By.CLASS_NAME, "summary_total_label"
    ).text

    subtotal = price_value(subtotal_text.split("$")[1])
    tax = price_value(tax_text.split("$")[1])
    total = price_value(total_text.split("$")[1])

    assert subtotal == Decimal("39.98")
    assert total == subtotal + tax


def test_TC15_cancel_checkout(driver):
    login(driver)
    add_product(driver)
    open_cart(driver)
    driver.find_element(By.ID, "checkout").click()

    driver.find_element(By.ID, "cancel").click()

    assert "cart" in driver.current_url
    assert PRODUCT in driver.find_element(By.CLASS_NAME, "cart_list").text
