
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_add_product_to_cart(page: Page):
    # Login
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    # Add product
    inventory = InventoryPage(page)
    inventory.add_first_product()

    # Verify cart count
    expect(inventory.get_cart_count()).to_have_text("1")


def test_view_cart(page: Page):
    # Login
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    # Add product and open cart
    inventory = InventoryPage(page)
    inventory.add_first_product()
    inventory.open_cart()

    # Verify cart page
    expect(page).to_have_url(
        "https://www.saucedemo.com/cart.html"
    )

    # Verify product
    expect(page.locator(".cart_item")).to_have_count(1)


def test_remove_product_from_cart(page: Page):
    # Login
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")

    # Add product
    inventory = InventoryPage(page)
    inventory.add_first_product()
    inventory.open_cart()

    # Remove product
    page.get_by_role("button", name="Remove").click()

    # Verify cart is empty
    expect(page.locator(".cart_item")).to_have_count(0)
    expect(inventory.get_cart_count()).to_have_count(0)
