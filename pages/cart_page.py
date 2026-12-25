from playwright.sync_api import Locator, Page


class CartPage:
    def __init__(self, page: Page) -> None:
        self.rows = page.locator("#cart_info_table tbody tr")
        self.empty_message = page.locator("#empty_cart")

    def row(self, product_name: str) -> Locator:
        return self.rows.filter(has_text=product_name)

    def remove(self, product_name: str) -> None:
        self.row(product_name).locator(".cart_quantity_delete").click()