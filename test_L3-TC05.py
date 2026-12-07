from playwright.sync_api import Page, expect


def test_sortprice(page: Page):
    page.goto("./products.html")
    page.get_by_role("combobox", name="Sort by").select_option("Price: low to high")
    prices = page.get_by_test_id("product-price")
    expect(prices.first).to_be_visible()
    raw_prices = prices.all_text_contents()
    stripped = []
    for p in raw_prices:
        stripped.append(float(p.strip("$")))
    assert stripped == sorted(stripped)