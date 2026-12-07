import allure
import pytest
import yaml
from common.request_client import RequestClient

client = RequestClient()

with open("data/users.yaml", encoding="utf-8") as f:
    raw = yaml.safe_load(f)
cases = [(c["id"], c["expected"]) for c in raw]

@allure.title("数据驱动查询 id={id}，预期状态码 {expected}")
@pytest.mark.parametrize("id, expected", cases)
def test_users_dd(base_url, id, expected):
    with allure.step(f"步骤1：请求 /users/{id}"):
        response = client.get(f"{base_url}/users/{id}")
    with allure.step(f"步骤2：断言状态码为{expected}"):
        print("实际返回的状态码是:", response.status_code)
        assert response.status_code == expected
