import pytest
from config import ENVS


def pytest_addoption(parser):
    parser.addoption("--env", default="qa")


@pytest.fixture(scope="session")
def env_config(request):
    return ENVS[request.config.getoption("--env")]


@pytest.fixture(scope="session")
def base_url(env_config):
    return env_config["base_url"]