
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def test_complete_checkout(page: Page):

    # Step 1: Login
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    # Step 2: Add product
    inventory = InventoryPage(page)
    inventory.add_first_product()
    inventory.open_cart()

    # Step 3: Start checkout
    checkout = CheckoutPage(page)
    checkout.start_checkout()

    # Step 4: Enter customer information
    checkout.enter_customer_details(
        "Prakriti", "Kafle", "44600"
    )

    # Step 5: Continue
    checkout.continue_checkout()

    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-two.html"
    )

    # Step 6: Finish order
    checkout.finish_order()

    # Step 7: Verify confirmation
    expect(page.locator(".complete-header")).to_have_text(
        "Thank you for your order!"
    )


def test_checkout_with_empty_information(page: Page):

    # Login
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    # Add product and open cart
    inventory = InventoryPage(page)
    inventory.add_first_product()
    inventory.open_cart()

    # Start checkout
    checkout = CheckoutPage(page)
    checkout.start_checkout()

    # Continue without entering information
    checkout.continue_checkout()

    # Verify validation error
    expect(page.locator("[data-test='error']")).to_be_visible()

    expect(page.locator("[data-test='error']")).to_contain_text(
        "First Name is required"
    )
