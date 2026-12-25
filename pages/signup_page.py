from playwright.sync_api import Locator, Page, expect


class RegisterAccount:
    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip("https://automationexercise.com")

        # Tahap 1: Signup awal di /login
        self.name_input: Locator = page.locator('[data-qa="signup-name"]')
        self.email_input: Locator = page.locator('[data-qa="signup-email"]')
        self.signup_button: Locator = page.locator('[data-qa="signup-button"]')

        # Tahap 2: Account Information & Address
        self.account_info_heading: Locator = page.get_by_text("Enter Account Information")
        self.title_mr_radio: Locator = page.locator("#id_gender1")
        self.title_mrs_radio: Locator = page.locator("#id_gender2")
        self.password_input: Locator = page.locator('[data-qa="password"]')
        self.day_select: Locator = page.locator('[data-qa="days"]')
        self.month_select: Locator = page.locator('[data-qa="months"]')
        self.year_select: Locator = page.locator('[data-qa="years"]')

        self.first_name_input: Locator = page.locator('[data-qa="first_name"]')
        self.last_name_input: Locator = page.locator('[data-qa="last_name"]')
        self.company_input: Locator = page.locator('[data-qa="company"]')
        self.address1_input: Locator = page.locator('[data-qa="address"]')
        self.address2_input: Locator = page.locator('[data-qa="address2"]')
        self.country_select: Locator = page.locator('[data-qa="country"]')
        self.state_input: Locator = page.locator('[data-qa="state"]')
        self.city_input: Locator = page.locator('[data-qa="city"]')
        self.zipcode_input: Locator = page.locator('[data-qa="zipcode"]')
        self.mobile_number_input: Locator = page.locator('[data-qa="mobile_number"]')
        self.create_account_button: Locator = page.locator('[data-qa="create-account"]')

        # Konfirmasi
        self.account_created_heading: Locator = page.get_by_text("Account Created!")
        self.continue_button: Locator = page.locator('[data-qa="continue-button"]')
        self.logged_in_banner: Locator = page.get_by_text("Logged in as")

    def open(self) -> "RegisterAccount":
        self.page.goto(f"{self.base_url}/login")
        return self

    def start_signup(self, name: str, email: str) -> None:
        self.name_input.fill(name)
        self.email_input.fill(email)
        self.signup_button.click()

    def expect_account_info_form(self) -> None:
        expect(self.account_info_heading).to_be_visible()

    def fill_password(self, password: str) -> None:
        self.password_input.fill(password)

    def fill_birth_date(self, day: str | int, month: str | int, year: str | int) -> None:
        # Di automationexercise.com, <select> memakai value string ("1".."31", "1".."12", "1990"..)
        self.day_select.select_option(str(day))
        self.month_select.select_option(str(month))
        self.year_select.select_option(str(year))

    def fill_address(
        self,
        first_name: str,
        last_name: str,
        address: str,
        country: str,
        state: str,
        city: str,
        zipcode: str,
        mobile_number: str,
        address2: str = "",
        company: str = "",
        title: str | None = None,
    ) -> None:
        if title == "Mr":
            self.title_mr_radio.check()
        elif title == "Mrs":
            self.title_mrs_radio.check()

        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        if company:
            self.company_input.fill(company)
        self.address1_input.fill(address)
        if address2:
            self.address2_input.fill(address2)
        self.country_select.select_option(country)
        self.state_input.fill(state)
        self.city_input.fill(city)
        self.zipcode_input.fill(zipcode)
        self.mobile_number_input.fill(mobile_number)

    def submit_registration(self) -> None:
        self.create_account_button.click()

    def complete_registration(self, user: dict) -> None:
        self.expect_account_info_form()
        self.fill_password(user["password"])
        self.fill_birth_date(user["birth_date"], user["birth_month"], user["birth_year"])
        self.fill_address(
            first_name=user["firstname"],
            last_name=user["lastname"],
            address=user["address1"],
            address2=user.get("address2", ""),
            company=user.get("company", ""),
            country=user["country"],
            state=user["state"],
            city=user["city"],
            zipcode=user["zipcode"],
            mobile_number=user["mobile_number"],
            title=user.get("title"),
        )
        self.submit_registration()

    def expect_account_created(self) -> None:
        expect(self.account_created_heading).to_be_visible()

    def continue_after_create(self) -> None:
        self.continue_button.click()

    def expect_logged_in(self) -> None:
        expect(self.logged_in_banner).to_be_visible()