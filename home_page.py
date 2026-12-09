from playwright.sync_api import Page

class HomePage:
    def __init__(self, page: Page):
        self.banner_account_link = page.get_by_test_id("account-link")
        