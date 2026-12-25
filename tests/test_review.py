from playwright.sync_api import Page, expect

from data.user_factory import build_user
from pages.review_page import ReviewPage


def test_login_and_review_product(page: Page, base_url: str):
    user = build_user()
    created = page.request.post(f"{base_url}/api/createAccount", form=user).json()
    assert created["responseCode"] == 201, created

    try:
        review = ReviewPage(page, base_url)
        review.open()
        review.login(user["email"], user["password"])
        expect(review.logged_in_banner).to_be_visible()

        review.open_product()
        review.submit_review(user["name"], user["email"], "Produknya bagus")
        expect(review.success_message).to_be_visible()
    finally:
        page.request.delete(
            f"{base_url}/api/deleteAccount",
            form={"email": user["email"], "password": user["password"]},
        )