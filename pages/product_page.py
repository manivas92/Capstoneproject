from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class ProductPage:

    search_box = (By.CSS_SELECTOR, "input[placeholder='Search']")
    add_to_cart = (By.CSS_SELECTOR, ".shelf-item__buy-btn")
    cart_icon = (By.ID, "shopping-cart")
    checkout_btn = (By.CSS_SELECTOR, ".buy-btn")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def search_product(self, product_name):
        search = self.wait.until(
            EC.visibility_of_element_located(self.search_box)
        )
        time.sleep(0.5)
        search.clear()
        search.send_keys(product_name)

    def add_product(self):

        self.wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "shelf-item"))
        )
        time.sleep(0.5)

        self.wait.until(
            EC.element_to_be_clickable(self.add_to_cart)
        ).click()
        time.sleep(0.5)

    def checkout(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.checkout_btn))
        time.sleep(0.5)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        self.driver.execute_script("arguments[0].click();", btn)
        time.sleep(0.5)