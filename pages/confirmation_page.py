from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

class ConfirmationPage:
    success_msg = (By.ID, "confirmation-message")
    download_pdf_btn = (By.ID, "downloadpdf")
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def verify_order_success(self):

        try:
            element = self.wait.until(
                EC.visibility_of_element_located(self.success_msg)
            )
            time.sleep(0.5)
            return True
        except TimeoutException:
            self.driver.save_screenshot("reports/confirmation_timeout.png")
            raise


    def download_invoice(self):
        try:
            receipt_link = self.wait.until(
                EC.element_to_be_clickable(self.download_pdf_btn)
            )

            self.driver.execute_script("arguments[0].scrollIntoView(true);", receipt_link)

            self.driver.execute_script("arguments[0].click();", receipt_link)

            time.sleep(0.5)

        except TimeoutException:
            self.driver.save_screenshot("reports/pdf_link_not_found.png")
            raise
        except Exception as e:
            raise
