from playwright.sync_api import Page

class ProductsPage:
    def __init__(self, page: Page):
        self.card = page.get_by_role("button", name="add to cart")
        self.progressbar = page.get_by_role("progressbar", name="Loading products")