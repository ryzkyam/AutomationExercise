from playwright.sync_api import Page, expect

class ReviewPage:
    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")
        self.email_input = page.locator('[data-qa="login-email"]')
        self.password_input = page.locator('[data-qa="login-password"]')
        self.login_button = page.locator('[data-qa="login-button"]')
        self.logged_in_banner = page.get_by_text("Logged in as")

        self.products_link = page.locator('a[href="/products"]')
        self.view_product = page.locator('a[href="/product_details/1"]')
        self.review_name = page.locator("#name")
        self.review_email = page.locator("#email")
        self.review_text = page.locator("#review")
        self.submit_button = page.locator("#button-review")
        self.success_message = page.get_by_text("Thank you for your review.")

    def open(self) -> None:
        self.page.goto(f"{self.base_url}/login")

    def login(self, email: str, password: str) -> None:
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()

    def open_product(self): 
        link = self.page.locator("a[href^='/product_details/']").first
        href = link.get_attribute("href")
        self.page.goto(f"{self.base_url}{href}")
        expect(self.review_name).to_be_visible()

    def submit_review(self, name: str, email: str, text: str) -> None:
        self.review_name.fill(name)
        self.review_email.fill(email)
        self.review_text.fill(text)
        self.submit_button.click()