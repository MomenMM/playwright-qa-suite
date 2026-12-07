from playwright.sync_api import Page, expect


def test_signin_qa(page: Page, env_config):
    page.goto("./")
    page.get_by_test_id("account-link").click() # there are two sign in links. we are aiming for the top banner one.
    page.get_by_role("textbox", name="Email").fill(env_config["email"])
    page.get_by_role("textbox", name="password").fill(env_config["password"])
    page.get_by_role("button", name="sign in").click()
    expect(page.get_by_role("heading", name="Hi, Demo")).to_be_visible()