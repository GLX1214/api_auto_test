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

def test_order_reduces_stock():
    before = get_stock()                             # 下单前：100
    resp = requests.post(f'{BASE}/orders', json={'num': 1})   # 调下单接口
    after = get_stock()                              # 下单后：99
    assert resp.status_code == 200                   # 接口说成功
    assert after == before - 1                       # 库里真减了 → 一致性成立
