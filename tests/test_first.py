import allure
from common.request_client import RequestClient

client = RequestClient()

@allure.title("查询存在用户 id=1——返回200")
def test_get_user_1(base_url):
    with allure.step("步骤1：请求 /users/1"):
        response = client.get(f"{base_url}/users/1")
    with allure.step("步骤2：断言状态码为200"):
        print("实际返回的状态码是:", response.status_code)
        assert response.status_code == 200

@allure.title("查询不存在用户 id=9999——返回404")
def test_get_user_404(base_url):
    with allure.step("步骤1：请求 /users/9999"):
        response = client.get(f"{base_url}/users/9999")
    with allure.step("步骤2：断言状态码为404"):
        print("实际返回的状态码是:", response.status_code)
        assert response.status_code == 404
