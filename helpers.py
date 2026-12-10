from playwright.sync_api import Page, expect
from login_page import LoginPage

def login_step(page : Page, env_config):
    login = LoginPage(page)
    login.email.fill(env_config["email"])
    login.password.fill(env_config["password"])
    login.signin_button.click()
    page.goto("./")