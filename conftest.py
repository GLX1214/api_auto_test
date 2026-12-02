import yaml
import pytest

@pytest.fixture(scope="session")
def base_url():
    with open("config/config.yaml") as f:
        config=yaml.safe_load(f)

    return config["base_url"]

