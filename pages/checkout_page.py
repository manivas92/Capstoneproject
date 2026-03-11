from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class CheckoutPage:
    first_name = (By.ID, "firstNameInput")
    last_name = (By.ID, "lastNameInput")
    address = (By.ID, "addressLine1Input")
    state = (By.ID, "provinceInput")
    postal = (By.ID, "postCodeInput")
    continue_btn = (By.ID, "checkout-shipping-continue")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def fill_details(self, firstname, lastname, addr, state_name, postal_code):

        try:
            first = self.wait.until(EC.element_to_be_clickable(self.first_name))
            first.clear()
            first.send_keys(firstname)
            time.sleep(0.5)
            self.driver.find_element(*self.last_name).send_keys(lastname)
            time.sleep(0.5)
            self.driver.find_element(*self.address).send_keys(addr)
            time.sleep(0.5)
            self.driver.find_element(*self.state).send_keys(state_name)
            time.sleep(0.5)
            self.driver.find_element(*self.postal).send_keys(postal_code)
            time.sleep(0.5)

            self.driver.find_element(*self.continue_btn).click()
        except Exception as e:
            raise
