
from playwright.sync_api import Page


class InventoryPage:

    def __init__(self, page: Page):
        self.page = page
        self.add_to_cart_button = page.get_by_role(
            "button", name="Add to cart"
        )
        self.cart_badge = page.locator(
            ".shopping_cart_badge"
        )
        self.cart_link = page.locator(
            ".shopping_cart_link"
        )

    def add_first_product(self):
        self.add_to_cart_button.first.click()

    def get_cart_count(self):
        return self.cart_badge

    def open_cart(self):
        self.cart_link.click()

