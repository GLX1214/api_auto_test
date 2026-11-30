import yaml

import pytest

from common.request_client import RequestClient

client=RequestClient()

raw=yaml.safe_load(open('data/users.yaml'))

cases = [(c["id"], c["expected"]) for c in raw]

with open("config/config.yaml", encoding="utf-8") as f:
    config = yaml.safe_load(f)   #把f文件里的内容用yaml安全加载出来，转化为python字典，然后赋值给config变量
base_url = config["base_url"]    #从config里获取base_url并赋值给base_url变量

@pytest.mark.parametrize("id, expected", cases)

def test_users_add(id,expected):
    response=client.get(f"{base_url}/users/{id}")

    print("实际返回的状态码是：",response.status_code)

    assert response.status_code == expected