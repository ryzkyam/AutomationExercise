from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.products_page import ProductsPage


def test_tambah_lalu_hapus_cart(page: Page):
    products = ProductsPage(page, "https://automationexercise.com")
    cart = CartPage(page)

    products.open()
    products.add_to_cart("Blue Top")
    products.view_cart()

    expect(cart.row("Blue Top")).to_be_visible()
    expect(cart.row("Blue Top").locator(".cart_quantity button")).to_have_text("1")

    cart.remove("Blue Top")
    expect(cart.empty_message).to_be_visible()