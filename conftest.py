import pytest
from config import ENVS
from helpers import login_step


def pytest_addoption(parser):
    parser.addoption("--env", default="qa")


@pytest.fixture(scope="session")
def env_config(request):
    return ENVS[request.config.getoption("--env")]


@pytest.fixture(scope="session")
def base_url(env_config):
    return env_config["base_url"]

@pytest.fixture
def logged_in(page, env_config, base_url):
    page.goto(f"{base_url}login.html")
    login_step(page, env_config)
    return page