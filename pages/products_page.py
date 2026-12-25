from playwright.sync_api import Page


class ProductsPage:
    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")
        self.product_cards = page.locator(".features_items .product-image-wrapper")
        self.view_cart_link = page.locator("#cartModal a[href='/view_cart']")

    def open(self) -> None:
        self.page.goto(f"{self.base_url}/products")

    def add_to_cart(self, product_name: str) -> None:
        card = self.product_cards.filter(has_text=product_name).first
        card.hover()
        card.locator(".product-overlay .add-to-cart").click()

    def view_cart(self) -> None:
        self.view_cart_link.click()