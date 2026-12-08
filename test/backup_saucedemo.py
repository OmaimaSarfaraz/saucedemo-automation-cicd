
import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"


# Helper function for valid login

def login(driver,user,pwd):

    wait=WebDriverWait(driver,10)

    wait.until(
        EC.visibility_of_element_located((By.ID,"user-name"))
    ).send_keys(user)

    driver.find_element(By.ID,"password").send_keys(pwd)

    driver.find_element(By.ID,"login-button").click()

    wait.until(EC.url_contains("inventory"))


# Helper function to find elements with wait

def find(driver,by,value):

    return WebDriverWait(driver,10).until(
        EC.presence_of_element_located((by,value))
    )


# Helper function to click elements with wait

def click(driver,by,value):

    WebDriverWait(driver,10).until(
        EC.element_to_be_clickable((by,value))
    ).click()


# Helper function for checkout

def checkout(driver):

    click(driver,By.CLASS_NAME,"shopping_cart_link")
    click(driver,By.ID,"checkout")

    find(driver,By.ID,"first-name").send_keys("Omaima")
    driver.find_element(By.ID,"last-name").send_keys("Sarfaraz")
    driver.find_element(By.ID,"postal-code").send_keys("75000")

    click(driver,By.ID,"continue")


# TC01: Open Website

def test_TC01_openWebsite(driver):

    assert driver.current_url==BASE_URL

    print("Test Case 1 passed")


# TC02: Verify Website Title
# INTENTIONALLY FAILING

def test_TC02(driver):

    assert driver.current_title==BASE_URL

    print("Test Case 2 passed")


# TC03: Login with valid credentials

def test_TC03(driver):

    login(driver,"standard_user","secret_sauce")

    assert "inventory" in driver.current_url

    print("Test Case 3 passed")


# TC04: Login with invalid credentials
# INTENTIONALLY FAILING

def test_TC04(driver):

    driver.find_element(By.ID,"user-name").send_keys("user")
    driver.find_element(By.ID,"password").send_keys("secret")
    driver.find_element(By.ID,"login-button").click()

    assert "inventory" in driver.current_url

    print("Test Case 4 passed")


# TC05: Verify Products

def test_TC05(driver):

    login(driver,"standard_user","secret_sauce")

    products=driver.find_elements(By.CLASS_NAME,"inventory_item_name")

    assert len(products)>0

    print("Test Case 5 passed")


# TC06: Verify Product List
# INTENTIONALLY FAILING

def test_TC06(driver):

    login(driver,"standard_user","secret_sauce")

    products=driver.find_elements(By.CLASS_NAME,"user")

    assert len(products)>0

    print("Test Case 6 passed")


# TC07: Add Product to Cart

def test_TC07(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    badge=find(driver,By.CLASS_NAME,"shopping_cart_badge")

    assert badge.text=="1"

    print("Test Case 7 passed")


# TC08: Verify Inventory Page

def test_TC08(driver):

    login(driver,"standard_user","secret_sauce")

    assert "inventory" in driver.current_url

    products=driver.find_elements(By.CLASS_NAME,"inventory_item_name")

    assert len(products)>0

    print("Test Case 8 passed")


# TC09: Sort Products A to Z

def test_TC09(driver):

    login(driver,"standard_user","secret_sauce")

    dropdown=find(driver,By.CLASS_NAME,"product_sort_container")

    Select(dropdown).select_by_value("az")

    products=driver.find_elements(By.CLASS_NAME,"inventory_item_name")

    names=[product.text for product in products]

    assert names==sorted(names)

    print("Test Case 9 passed")


# TC10: Sort Products Z to A

def test_TC10(driver):

    login(driver,"standard_user","secret_sauce")

    dropdown=find(driver,By.CLASS_NAME,"product_sort_container")

    Select(dropdown).select_by_value("za")

    products=driver.find_elements(By.CLASS_NAME,"inventory_item_name")

    names=[product.text for product in products]

    assert names==sorted(names,reverse=True)

    print("Test Case 10 passed")


# TC11: Add Multiple Products

def test_TC11(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    click(driver,By.ID,"add-to-cart-sauce-labs-bike-light")

    badge=find(driver,By.CLASS_NAME,"shopping_cart_badge")

    assert badge.text=="2"

    print("Test Case 11 passed")


# TC12: Remove Product from Inventory

def test_TC12(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    click(driver,By.ID,"add-to-cart-sauce-labs-bike-light")

    click(driver,By.ID,"remove-sauce-labs-backpack")

    badge=find(driver,By.CLASS_NAME,"shopping_cart_badge")

    assert badge.text=="1"

    print("Test Case 12 passed")


# TC13: Open Shopping Cart

def test_TC13(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    click(driver,By.CLASS_NAME,"shopping_cart_link")

    assert "cart" in driver.current_url

    products=driver.find_elements(By.CLASS_NAME,"cart_item")

    assert len(products)==1

    print("Test Case 13 passed")


# TC14: Verify Cart Product Details

def test_TC14(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    click(driver,By.CLASS_NAME,"shopping_cart_link")

    product=find(driver,By.CLASS_NAME,"cart_item")

    name=product.find_element(By.CLASS_NAME,"inventory_item_name").text

    price=product.find_element(By.CLASS_NAME,"inventory_item_price").text

    quantity=product.find_element(By.CLASS_NAME,"cart_quantity").text

    description=product.find_element(By.CLASS_NAME,"inventory_item_desc").text

    assert name=="Sauce Labs Backpack"
    assert price.startswith("$")
    assert quantity=="1"
    assert description!=""

    print("Test Case 14 passed")


# TC15: Remove Product from Cart

def test_TC15(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    click(driver,By.ID,"add-to-cart-sauce-labs-bike-light")

    click(driver,By.CLASS_NAME,"shopping_cart_link")

    click(driver,By.ID,"remove-sauce-labs-backpack")

    products=driver.find_elements(By.CLASS_NAME,"inventory_item_name")

    names=[product.text for product in products]

    assert "Sauce Labs Backpack" not in names
    assert "Sauce Labs Bike Light" in names

    print("Test Case 15 passed")


# TC16: Continue Shopping

def test_TC16(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    click(driver,By.CLASS_NAME,"shopping_cart_link")

    click(driver,By.ID,"continue-shopping")

    assert "inventory" in driver.current_url

    print("Test Case 16 passed")


# TC17: Open Checkout Page

def test_TC17(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    click(driver,By.CLASS_NAME,"shopping_cart_link")

    click(driver,By.ID,"checkout")

    assert "checkout-step-one" in driver.current_url

    assert find(driver,By.ID,"first-name").is_displayed()

    print("Test Case 17 passed")


# TC18-TC21: Checkout Validation

@pytest.mark.parametrize(
    "first,last,postal,error",
    [
        ("","","","Error: First Name is required"),
        ("","Sarfaraz","75000","Error: First Name is required"),
        ("Omaima","","75000","Error: Last Name is required"),
        ("Omaima","Sarfaraz","","Error: Postal Code is required")
    ],
    ids=[
        "TC18_empty_form",
        "TC19_missing_first_name",
        "TC20_missing_last_name",
        "TC21_missing_postal_code"
    ]
)

def test_TC18_to_TC21(driver,first,last,postal,error):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    click(driver,By.CLASS_NAME,"shopping_cart_link")

    click(driver,By.ID,"checkout")

    find(driver,By.ID,"first-name").send_keys(first)

    driver.find_element(By.ID,"last-name").send_keys(last)

    driver.find_element(By.ID,"postal-code").send_keys(postal)

    click(driver,By.ID,"continue")

    message=WebDriverWait(driver,10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR,"[data-test='error']")
        )
    ).text

    assert message==error

    print("Checkout validation test passed")


# TC22: Checkout with Valid Information

def test_TC22(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    checkout(driver)

    assert "checkout-step-two" in driver.current_url

    assert find(driver,By.CLASS_NAME,"summary_info").is_displayed()

    print("Test Case 22 passed")


# TC23: Verify Order Total

def test_TC23(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    checkout(driver)

    item_total=find(driver,By.CLASS_NAME,"summary_subtotal_label").text

    tax=find(driver,By.CLASS_NAME,"summary_tax_label").text

    total=find(driver,By.CLASS_NAME,"summary_total_label").text

    item_total=float(item_total.split("$")[1])

    tax=float(tax.split("$")[1])

    total=float(total.split("$")[1])

    assert item_total>0
    assert tax>0
    assert abs(total-(item_total+tax))<0.01

    print("Test Case 23 passed")


# TC24: Finish Order

def test_TC24(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    checkout(driver)

    click(driver,By.ID,"finish")

    message=find(driver,By.CLASS_NAME,"complete-header").text

    assert message=="Thank you for your order!"

    print("Test Case 24 passed")


# TC25: Back Home after Order Completion

def test_TC25(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"add-to-cart-sauce-labs-backpack")

    checkout(driver)

    click(driver,By.ID,"finish")

    click(driver,By.ID,"back-to-products")

    assert "inventory" in driver.current_url

    print("Test Case 25 passed")


# TC26: Logout

def test_TC26(driver):

    login(driver,"standard_user","secret_sauce")

    click(driver,By.ID,"react-burger-menu-btn")

    logout=WebDriverWait(driver,10).until(
        EC.element_to_be_clickable((By.ID,"logout_sidebar_link"))
    )

    logout.click()

    assert find(driver,By.ID,"login-button").is_displayed()

    print("Test Case 26 passed")
