from playwright.sync_api import Page, expect
from home_page import HomePage
from helpers import login_step


def test_signin_qa(page: Page, env_config):
    homepage = HomePage(page)
    page.goto("./")
    homepage.banner_account_link.click() # there are two sign in links. we are aiming for the top banner one.
    login_step(page, env_config)
    expect(page.get_by_role("heading", name="Hi, Demo")).to_be_visible()