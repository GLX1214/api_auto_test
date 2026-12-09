from flask import Flask, request, jsonify
import pymysql

app = Flask(__name__)

def get_conn():
    return pymysql.connect(host='127.0.0.1', user='tester',
                           password='123456', database='testdb', charset='utf8mb4')

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    if data.get('username') == 'admin' and data.get('password') == '123456':
        return jsonify({'msg': '登录成功', 'token': 'fake-token-123'})
    return jsonify({'msg': '用户名或密码错误'}), 401

@app.route('/products', methods=['GET'])
def products():
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("SELECT id, name, stock FROM product")
        rows = cur.fetchall()
    conn.close()
    return jsonify([{'id': r[0], 'name': r[1], 'stock': r[2]} for r in rows])

@app.route('/products/1', methods=['GET'])
def product():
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
    return jsonify({'msg': '下单成功', 'current_stock': stock})

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    if 1 <= user_id <= 10:
        return jsonify({'id': user_id, 'name': '张三', 'email': 'user@example.com'})
    return jsonify({'msg': '用户不存在'}), 404

app.run(port=5001)
