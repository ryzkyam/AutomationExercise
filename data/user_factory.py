import uuid


def build_user(**override):
    """Data user dummy dengan email unik. Field bisa ditimpa lewat argumen."""
    user = {
        "name": "QA Test", "email": f"qa_{uuid.uuid4().hex[:10]}@example.com",
        "password": "Test12345!", "title": "Mr",
        "birth_date": "1", "birth_month": "1", "birth_year": "2000",
        "firstname": "QA", "lastname": "Test", "company": "QA",
        "address1": "Jalan Test 1", "address2": "-", "country": "India",
        "zipcode": "12345", "state": "Test", "city": "Test",
        "mobile_number": "08123456789",
    }
    user.update(override)
    return user

