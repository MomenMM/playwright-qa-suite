from playwright.sync_api import Page, expect
from products_page import ProductsPage

def test_spinner_load (logged_in):
    logged_in.get_by_role("link", name="Shop", exact=True).click()
    products = ProductsPage(logged_in)
    expect(products.progressbar).to_be_visible()
    expect(products.card.first).to_be_visible()
    expect(products.progressbar).to_be_hidden()