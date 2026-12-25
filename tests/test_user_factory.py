from playwright.sync_api import Page, expect

from data.user_factory import build_user


def test_login_valid_ui(page: Page):
    user = build_user()
    login = {"email": user["email"], "password": user["password"]}
    base = "https://automationexercise.com"
    created = page.request.post(f"{base}/api/createAccount", form=user).json()
    assert created["responseCode"] == 201, created

    try:
        page.goto(f"{base}/login")
        page.locator('[data-qa="login-email"]').fill(user["email"])
        page.locator('[data-qa="login-password"]').fill(user["password"])
        page.locator('[data-qa="login-button"]').click()
        expect(page.get_by_text("Logged in as")).to_be_visible()
    finally:
        page.request.delete(f"{base}/api/deleteAccount", form=login)