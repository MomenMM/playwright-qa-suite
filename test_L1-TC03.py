from playwright.sync_api import Page, expect



def test_homepage_qa(page: Page, env_config):
    page.goto("./login.html")
    expect(page.get_by_role("heading", name="Sign in")).to_be_visible()
    email_input = page.get_by_role("textbox", name="Email")
    email_input.fill(env_config["email"])
    expect(email_input).to_have_value(env_config["email"])
    password_input = page.get_by_role("textbox", name="Password")
    password_input.fill(env_config["password"])
    expect(password_input).to_have_attribute("type", "password")
    page.get_by_role("button", name="Sign in").click()
    expect(page.get_by_role("heading", name="Hi, demo")).to_be_visible()
    page.get_by_role("img", name="playwithweb").click()
    expect(page).to_have_title("PlayWithWeb | Web automation practice website with 130 Playwright test cases")
    expect(page.get_by_role("heading", name="Gear up for less")).to_be_visible()
