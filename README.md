# api_auto_test · 接口自动化测试框架

基于 pytest + requests 的接口自动化测试项目，支持分层管理、配置驱动、数据驱动与异常场景覆盖。

## 技术栈

Python 3.10 · pytest · requests · PyYAML · Allure · Git

## 快速开始

```bash
git clone https://github.com/GLX1214/api_auto_test.git
cd api_auto_test
pip3 install -r requirements.txt
python3 -m pytest
```

## 项目结构

```text
api_auto_test/
├── config/config.yaml          # 接口地址等配置
├── common/request_client.py    # 请求封装类
├── tests/                      # 测试用例（test_first / test_users）
├── data/                       # YAML 测试数据（W2 加入）
├── pytest.ini                  # 测试目录与默认参数配置
└── requirements.txt            # 依赖清单
```

## 当前能力

- 请求封装与用例分离，配置与代码解耦
- 正常场景（200）与异常场景（404）断言
- pytest.ini 统一 -v -s 参数，clone 后一条命令运行

## 被测系统

本地自建业务服务（Flask + pymysql + MySQL），模拟电商核心流程，替代公开 Mock API。

提供 5 个接口：

| 接口 | 方法 | 说明 |
|---|---|---|
| /login | POST | 登录，返回 token |
| /products | GET | 商品列表 |
| /products/1 | GET | 单个商品 |
| /orders | POST | 下单，扣减库存 |
| /users/{id} | GET | 用户查询（兼容原有用例） |

启动：`python3 shop_server.py`（5001 端口）

> 迁移说明：原用例基于 jsonplaceholder，迁移时仅修改 config.yaml 的 base_url 指向本地服务，
> 并为服务补充 /users/{id} 接口，原有 8 条用例无需改动全部通过——配置与用例解耦。


## 数据验证链路

```mermaid
graph TD
    A[pytest 测试脚本] --> B[Flask 本地服务]
    B --> C[(MySQL 数据库)]
```

## 测试报告

使用 Allure 生成可视化测试报告，报告展示每条用例的中文标题、执行步骤和通过状态。

![Allure 测试报告](images/allure-report.png)

### 怎么生成报告

```bash
# 1. 确保被测服务已启动（另一个终端）
python3 app.py

# 2. 跑测试并生成 Allure 数据
python3 -m pytest tests/ --alluredir=reports/allure-results

# 3. 打开报告（自动打开浏览器）
allure serve reports/allure-results
