import allure
import requests
import pymysql

BASE = 'http://127.0.0.1:5000'

def get_stock():
    conn = pymysql.connect(host='127.0.0.1', user='tester',
                           password='123456', database='testdb', charset='utf8mb4')
    with conn.cursor() as cur:
        cur.execute("SELECT stock FROM product WHERE id=1")
        stock = cur.fetchone()[0]
    conn.close()
    return stock

@allure.title("下单成功——库存真实扣减一致性验证")
def test_order_reduces_stock():
    with allure.step("步骤1：下单前查询库存"):
        before = get_stock()
    with allure.step("步骤2：调用下单接口"):
        resp = requests.post(f'{BASE}/orders', json={'num': 1})
    with allure.step("步骤3：下单后再次查询库存"):
        after = get_stock()
    with allure.step("步骤4：断言接口成功且库存减1"):
        assert resp.status_code == 200
        assert after == before - 1
