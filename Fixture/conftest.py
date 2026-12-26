import re

import pytest
from playwright.sync_api import Page

from config import get_base_url
from data.user_factory import build_user

AD_PATTERN = re.compile(
    r"googlesyndication|doubleclick|googleadservices|adservice\.google"
)


@pytest.fixture
def page(page: Page):
    page.route(AD_PATTERN, lambda route: route.abort())
    yield page


@pytest.fixture(scope="session")
def base_url() -> str:
    return get_base_url()


@pytest.fixture
def registered_user(page: Page, base_url: str) -> dict:
    user = build_user()
    created = page.request.post(f"{base_url}/api/createAccount", form=user).json()
    assert created.get("responseCode") == 201, created

    try:
        yield user
    finally:
        deleted = page.request.delete(
            f"{base_url}/api/deleteAccount",
            form={"email": user["email"], "password": user["password"]},
        )
        assert deleted.ok, f"Cleanup gagal: {deleted.status} {deleted.text()}"