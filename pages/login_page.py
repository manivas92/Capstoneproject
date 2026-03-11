import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    signin_btn = (By.ID, "signin")
    username_dropdown = (By.ID, "username")
    password_dropdown = (By.ID, "password")
    login_btn = (By.ID, "login-btn")


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def login(self, username, password):
        # Click Sign In
        self.wait.until(
            EC.element_to_be_clickable(self.signin_btn)
        ).click()
        time.sleep(0.5)

        # Select Username
        self.wait.until(
            EC.element_to_be_clickable(self.username_dropdown)
        ).click()

        user_option = (By.XPATH, f"//div[text()='{username}']")
        self.wait.until(
            EC.element_to_be_clickable(user_option)
        ).click()
        time.sleep(0.5)

        # Select Password
        self.wait.until(
            EC.element_to_be_clickable(self.password_dropdown)
        ).click()

        pass_option = (By.XPATH, f"//div[text()='{password}']")
        self.wait.until(
            EC.element_to_be_clickable(pass_option)
        ).click()
        time.sleep(0.5)

        # Click Login
        self.wait.until(
            EC.element_to_be_clickable(self.login_btn)
        ).click()
        time.sleep(0.5)