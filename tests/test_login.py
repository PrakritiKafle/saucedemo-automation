
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_login_page_loads(page: Page):
    login_page = LoginPage(page)
    login_page.open()

    expect(page).to_have_title("Swag Labs")
    expect(login_page.username).to_be_visible()
    expect(login_page.password).to_be_visible()
    expect(login_page.login_button).to_be_visible()


def test_valid_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
    expect(page.locator(".title")).to_have_text("Products")


def test_invalid_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("wrong_user", "wrong_password")

    expect(page.locator("[data-test='error']")).to_be_visible()


def test_empty_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login("", "")

    expect(page.locator("[data-test='error']")).to_be_visible()
