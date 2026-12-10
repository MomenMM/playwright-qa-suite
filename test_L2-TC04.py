from playwright.sync_api import Page, expect
from login_page import LoginPage

def test_wrongpass_qa(page: Page, env_config):
    login = LoginPage(page)

    page.goto("./login.html")
    expect(page.get_by_role("heading", name="sign in")).to_be_visible()
    login.email.fill(env_config["email"])
    login.password.fill("wrong")
    login.signin_button.click()
    expect(page.get_by_text("Invalid email or password.")).to_be_visible()
    login.password.fill(env_config["password"])
    login.signin_button.click()
    expect(page.get_by_role("heading", name="Hi, Demo")).to_be_visible()
