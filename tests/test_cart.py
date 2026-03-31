from selenium.webdriver.common.by import By
from utils.driver_setup import get_driver

def test_add_to_cart():
    driver = get_driver()
    driver.get("https://www.saucedemo.com/")

    # Login
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Add product
    driver.find_element(By.CLASS_NAME, "btn_inventory").click()

    # Verify cart
    cart_count = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert cart_count == "1"

    driver.quit()