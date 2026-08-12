from playwright.sync_api import Page
from Utilities.config_reader import get_config
from Pages.BasePage import BasePage

config = get_config()


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.logo_icon = page.get_by_alt_text("company-branding")
        self.username_required_text = page.locator("//span[text()='Required']").first
        self.password_required_text = page.locator("//span[text()='Required']").last
        self.forgot_password_link = page.get_by_text("Forgot your password?")
        self.error_message = page.get_by_text("Invalid credentials")

    def goto(self):
        self.page.goto(config["BASE_URL"])

    def do_login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_login_page_title(self):
        return self.page.title()

    def is_logo_exist(self):
        return self.logo_icon.is_visible()

    def is_login_button_exist(self):
        return self.login_button.is_visible()

    def is_login_button_enabled(self):
        return self.login_button.is_enabled()

    def is_username_field_exist(self):
        return self.username_input.is_visible()

    def is_password_field_exist(self):
        return self.password_input.is_visible()

    def get_username_required_text(self):
        return self.username_required_text.text_content()

    def get_password_required_text(self):
        return self.password_required_text.text_content()


    def get_error_message(self):
        return self.error_message.text_content()
