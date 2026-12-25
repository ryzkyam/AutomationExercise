from playwright.sync_api import Page

from data.user_factory import build_user
from pages.signup_page import RegisterAccount


def test_register_account_ui(page: Page, base_url: str) -> None:
    user = build_user()
    register_page = RegisterAccount(page, base_url)

    register_page.open()
    register_page.start_signup(user["name"], user["email"])
    register_page.complete_registration(user)
    register_page.expect_account_created()
    register_page.continue_after_create()
    register_page.expect_logged_in()

    deleted = page.request.delete(
        f"{base_url}/api/deleteAccount",
        form={"email": user["email"], "password": user["password"]},
    )
    assert deleted.ok