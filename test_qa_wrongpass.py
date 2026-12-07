from playwright.sync_api import Page, expect


def test_wrongpass_qa(page: Page, env_config):
    page.goto("./login.html")
    expect(page.get_by_role("heading", name="sign in")).to_be_visible()
    page.get_by_role("textbox", name="email").fill(env_config["email"])
    page.get_by_role("textbox", name=("password")).fill("wrong")
    page.get_by_role("button", name="sign in").click()
    expect(page.get_by_text("Invalid email or password.")).to_be_visible()
    page.get_by_role("textbox", name=("password")).fill(env_config["password"])
    page.get_by_role("button", name="sign in").click()
    expect(page.get_by_role("heading", name="Hi, Demo")).to_be_visible()
