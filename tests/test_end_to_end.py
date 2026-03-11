import pytest
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.checkout_page import CheckoutPage
from pages.confirmation_page import ConfirmationPage
from utils.excel_reader import get_test_data
from utils.logger import get_logger

logger = get_logger()

@pytest.mark.parametrize(
    "username,password,firstname,lastname,address,state,postal,product_name",
    get_test_data()
)
def test_end_to_end(driver, username, password, firstname, lastname, address, state, postal, product_name):
    logger.info(f"--- Starting Test Case for Product: {product_name} ---")
    driver.get("https://bstackdemo.com/")
    driver.implicitly_wait(10)

    assert "StackDemo" in driver.title, f"Failed to load site. Title was: {driver.title}"

    #Create Page Objects
    login = LoginPage(driver)
    product = ProductPage(driver)
    checkout = CheckoutPage(driver)
    confirmation = ConfirmationPage(driver)

    #LOGIN
    logger.info(f"Logging in with user: {username}")
    login.login(username, password)

    #PRODUCT
    logger.info(f"Searching for product: {product_name}")
    product.search_product(product_name)

    logger.info(f"Adding {product_name} to cart")
    product.add_product()

    logger.info("Proceeding to checkout")
    product.checkout()

    #CHECKOUT
    logger.info(f"Filling shipping details for {firstname} {lastname}")
    checkout.fill_details(firstname, lastname, address, state, postal)

    #CONFIRMATION
    logger.info("Verifying order status")
    is_confirmed = confirmation.verify_order_success()

    assert is_confirmed is True, "Order confirmation message was not displayed!"

    logger.info("Initiating receipt download (PDF)")
    confirmation.download_invoice()

    logger.info(f"--- Test Completed Successfully for {product_name} ---")