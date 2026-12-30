from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from utils.config import Config


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.email_input = page.get_by_test_id("login-email")
        self.password_input = page.get_by_test_id("login-password")
        self.login_button = page.get_by_test_id("login-button")
        self.error_message = page.get_by_test_id("login-error")
        self.user_email = page.get_by_test_id("user-email")

    def open(self) -> None:
        self.navigate(Config.BASE_URL)

    def login(self, email: str = Config.EMAIL, password: str = Config.PASSWORD) -> None:
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()

    def assert_login_successful(self) -> None:
        expect(self.user_email).to_be_visible()

    def assert_login_failed(self) -> None:
        expect(self.error_message).to_be_visible()
