import uuid

import pytest

BASE_URL = "https://automationexercise.com"
NOT_SUPPORTED = "This request method is not supported."


@pytest.fixture(scope="session")
def api(playwright):
    context = playwright.request.new_context(base_url=BASE_URL)
    yield context
    context.dispose()


def new_user():
    return {
        "name": "QA Test", "email": f"qa_{uuid.uuid4().hex[:10]}@example.com",
        "password": "Test12345!", "title": "Mr",
        "birth_date": "1", "birth_month": "1", "birth_year": "2000",
        "firstname": "QA", "lastname": "Test", "company": "QA",
        "address1": "Jalan Test 1", "address2": "-", "country": "India",
        "zipcode": "12345", "state": "Test", "city": "Test",
        "mobile_number": "08123456789",
    }


def credentials(user):
    return {"email": user["email"], "password": user["password"]}


def check(response, code, message=None):
    # API ini membalas HTTP 200; status aslinya ada di "responseCode" pada body.
    body = response.json()
    assert body["responseCode"] == code, body
    if message:
        assert body["message"] == message, body
    return body


@pytest.fixture
def user(api):
    data = new_user()
    check(api.post("/api/createAccount", form=data), 201)
    yield data
    api.delete("/api/deleteAccount", form=credentials(data))


def test_api01_get_products(api):
    assert check(api.get("/api/productsList"), 200)["products"]


def test_api02_post_products(api):
    check(api.post("/api/productsList"), 405, NOT_SUPPORTED)


def test_api03_get_brands(api):
    assert check(api.get("/api/brandsList"), 200)["brands"]


def test_api04_put_brands(api):
    check(api.put("/api/brandsList"), 405, NOT_SUPPORTED)


def test_api05_search_product(api):
    response = api.post("/api/searchProduct", form={"search_product": "top"})
    assert check(response, 200)["products"]


def test_api06_search_without_parameter(api):
    check(api.post("/api/searchProduct"), 400,
          "Bad request, search_product parameter is missing in POST request.")


def test_api07_login_valid(api, user):
    check(api.post("/api/verifyLogin", form=credentials(user)), 200, "User exists!")


def test_api08_login_without_email(api):
    check(api.post("/api/verifyLogin", form={"password": "salah123"}), 400,
          "Bad request, email or password parameter is missing in POST request.")


def test_api09_delete_verify_login(api):
    check(api.delete("/api/verifyLogin"), 405, NOT_SUPPORTED)


def test_api10_login_invalid(api):
    form = {"email": new_user()["email"], "password": "salah123"}
    check(api.post("/api/verifyLogin", form=form), 404, "User not found!")


def test_api11_create_account(api):
    data = new_user()
    try:
        check(api.post("/api/createAccount", form=data), 201, "User created!")
    finally:
        api.delete("/api/deleteAccount", form=credentials(data))


def test_api12_delete_account(api, user):
    response = api.delete("/api/deleteAccount", form=credentials(user))
    check(response, 200, "Account deleted!")


def test_api13_update_account(api, user):
    updated = {**user, "city": "Bogor"}
    check(api.put("/api/updateAccount", form=updated), 200, "User updated!")


def test_api14_get_user_by_email(api, user):
    response = api.get("/api/getUserDetailByEmail", params={"email": user["email"]})
    assert check(response, 200)["user"]["email"] == user["email"]
