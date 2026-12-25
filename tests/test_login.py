from playwright.sync_api import Page, expect


def test_login_password_salah(page: Page):
    page.goto("https://automationexercise.com/login")
    page.locator('[data-qa="login-email"]').fill("tidakterdaftar@example.com")
    page.locator('[data-qa="login-password"]').fill("salah123")
    page.locator('[data-qa="login-button"]').click()
    expect(page.get_by_text("Your email or password is incorrect!")).to_be_visible()
