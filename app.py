from flask import Flask, request, jsonify
import pymysql

app = Flask(__name__)

def get_conn():
    return pymysql.connect(host='127.0.0.1', user='tester',
                           password='123456', database='testdb', charset='utf8mb4')

@app.route('/products/1', methods=['GET'])
def get_product():
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("SELECT id, name, stock FROM product WHERE id=1")
        row = cur.fetchone()
    conn.close()
    return jsonify({'id': row[0], 'name': row[1], 'stock': row[2]})

@app.route('/orders', methods=['POST'])
def create_order():
    num = request.json.get('num', 1)
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("UPDATE product SET stock = stock - %s WHERE id=1", (num,))
        conn.commit()
        cur.execute("SELECT stock FROM product WHERE id=1")
        stock = cur.fetchone()[0]
    conn.close()
    return jsonify({'msg': '下单成功', 'current_stock': stock}), 200

app.run(port=5000)
