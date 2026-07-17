from playwright.sync_api import Page, Locator


class SignInPage:
    def __init__(self, page: Page):
        self.page = page
        self.email_input: Locator = page.locator('#signInName')
        self.password_input: Locator = page.locator('#password')
        self.remember_me_checkbox: Locator = page.locator('#kr_remember_me_adi_true')
        self.sign_in_btn: Locator = page.locator('#continue')
        self.error_message: Locator = page.locator('[role="alert"], .error-message, #errorMessage')
        self.password_required_error: Locator = page.locator('.error.itemLevel.show')
        self.account_nav_btn: Locator = page.locator('[data-testid="AccountMenuButton"]')

    def fill_email(self, username: str):
        self.email_input.click()
        self.email_input.fill(username)

    def fill_password(self, password: str):
        self.password_input.click()
        self.password_input.fill(password)

    def ensure_remember_me_selected(self):
        if not self.remember_me_checkbox.is_checked():
            self.remember_me_checkbox.check()

    def click_sign_in(self):
        self.sign_in_btn.click()

    def is_login_error_displayed(self) -> bool:
        return self.error_message.is_visible()

    def is_password_required_error_displayed(self) -> bool:
        return self.password_required_error.is_visible()

    def is_signed_in(self) -> bool:
        return self.account_nav_btn.is_visible()
