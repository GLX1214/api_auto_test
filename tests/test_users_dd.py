import yaml

import pytest

from common.request_client import RequestClient

client=RequestClient()

#open('data/users.yaml')：打开data/users.yaml文件，返回文件对象
#yaml.safe_load(...)：安全解析/加载YAML内容，转换为Python对象
raw=yaml.safe_load(open('data/users.yaml')) #安全解析data/users.yaml中的YAML内容，转换为Python对象，赋值给raw

#从raw的每个字典的元素中提取id和expected，组成元组列表赋值给cases
cases = [(c["id"], c["expected"]) for c in raw]  


with open("config/config.yaml", encoding="utf-8") as f:
    config = yaml.safe_load(f)   #把f文件里的内容用yaml安全加载出来，转化为python字典，然后赋值给config变量
base_url = config["base_url"]    #从config里获取base_url并赋值给base_url变量

#pytest 的参数化测试装饰器：让同一个测试函数用多组参数分别运行，每组参数生成一个独立的测试用例。
@pytest.mark.parametrize("id, expected", cases)

def test_users_add(id,expected):
    response=client.get(f"{base_url}/users/{id}")#向{base_url}/users/{id}发起GET请求，将响应赋值给 response

    print("实际返回的状态码是：",response.status_code)

    assert response.status_code == expected