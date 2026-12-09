from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email = page.get_by_role("textbox", name="email")
        self.password = page.get_by_role("textbox", name="password")
        self.signin_button = page.get_by_role("button", name="sign in")