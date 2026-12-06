# 饲养记录本 (pig-notes)

一个用 FastAPI 写的猪场饲养记录后端：管理栏舍、记录每次饲喂量，并提供统计接口。
这是一个学习项目，目的是把一个后端请求从进来到出去的完整链路亲手走一遍：路由、参数校验、依赖注入、ORM、中间件、配置、自动化测试。

## 技术栈

- Python 3.10+
- FastAPI + Uvicorn
- SQLAlchemy 2.x（ORM）
- Pydantic（数据校验）
- MySQL（通过 PyMySQL 连接），开发时也可用 SQLite
- pytest + httpx（自动化测试，使用内存 SQLite，不碰真实数据库）

## 目录结构

```
pig-notes/
├── main.py            # 创建 app、挂路由、加中间件、启动时建表
├── config.py          # 读取 .env 环境变量
├── database.py        # 引擎、会话工厂、Base
├── deps.py            # 依赖：get_db、get_pen_or_404
├── models.py          # ORM 模型（对着数据库）
├── schemas.py         # Pydantic 模型（对着接口）
├── routers/
│   ├── __init__.py
│   ├── pens.py        # 栏舍接口
│   └── feeds.py       # 饲喂记录与统计接口
├── tests/
│   └── test_api.py
├── pytest.ini
├── .env.example       # 配置模板（需复制为 .env）
└── requirements.txt
```

## 快速开始

### 1. 获取代码并安装依赖

```bash
git clone <仓库地址>
cd pig-notes
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. 配置数据库

复制配置模板：

```bash
cp .env.example .env
```

编辑 `.env`，设置 `DATABASE_URL`。

**使用 SQLite（最简单，无需安装数据库）：**

```dotenv
DATABASE_URL=sqlite:///./pig.db
```

**使用 MySQL：**

先建库：

```sql
CREATE DATABASE pigdb DEFAULT CHARSET utf8mb4;
```

再配置连接串：

```dotenv
DATABASE_URL=mysql+pymysql://用户名:密码@127.0.0.1:3306/pigdb?charset=utf8mb4
```

> `.env` 含有密码，已写入 `.gitignore`，不要提交到仓库。

### 3. 启动服务

```bash
uvicorn main:app --reload
```

- 服务地址：http://127.0.0.1:8000
- 交互式接口文档：http://127.0.0.1:8000/docs

服务启动时会自动建表（只创建不存在的表）。

## 接口列表

### 栏舍

| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/pens` | 新建栏舍（名称不可重复，重复返回 409） |
| GET | `/pens` | 栏舍列表，支持分页参数 `skip`、`limit` |
| GET | `/pens/{pen_id}` | 查看单个栏舍，不存在返回 404 |

### 饲喂记录

| 方法 | 路径 | 说明 |
|---|---|---|
| POST | `/pens/{pen_id}/feeds` | 给某个栏舍添加一条饲喂记录 |
| GET | `/pens/{pen_id}/feeds` | 查看某个栏舍的饲喂记录（按时间倒序） |
| GET | `/pens/{pen_id}/stats` | 统计：记录条数、总喂料量、平均每头喂料量 |

### 请求示例

新建栏舍：

```bash
curl -X POST http://127.0.0.1:8000/pens \
  -H "Content-Type: application/json" \
  -d '{"name": "A1", "pig_count": 20}'
```

添加饲喂记录：

```bash
curl -X POST http://127.0.0.1:8000/pens/1/feeds \
  -H "Content-Type: application/json" \
  -d '{"feed_kg": 2.7}'
```

查看统计：

```bash
curl http://127.0.0.1:8000/pens/1/stats
```

## 运行测试

```bash
pytest -v
```

测试使用内存 SQLite，通过替换 `get_db` 依赖实现，不会读写真实数据库，也不需要 MySQL 在线。

## 设计要点

- **ORM 模型与 Pydantic 模型分离**：`models.py` 对着数据库，`schemas.py` 对着接口，返回时通过 `response_model` 过滤字段。
- **依赖注入**：`get_db` 负责会话的开启和关闭；`get_pen_or_404` 复用"栏舍不存在则返回 404"的逻辑。
- **中间件**：记录每个请求的耗时，并写入响应头 `X-Process-Time-ms`。
- **配置与代码分离**：数据库连接串放在 `.env`，通过 `config.py` 读取。
- **换数据库只改一行**：ORM 把具体数据库隔离在 engine 里，切换 SQLite / MySQL 只需修改 `DATABASE_URL`。

## 注意事项

- `create_all` 只创建不存在的表，**不会修改已有表**。开发阶段改了模型字段后，需要删除旧表（或旧的 `pig.db`）重新建表；正式项目应使用 Alembic 做迁移。
- 修改依赖后，记得更新依赖清单：`pip freeze > requirements.txt`。

## 后续计划

- 补充栏舍的修改（PUT）和删除（DELETE）接口
- 扩展母猪、配种记录、免疫记录等表
- 将统计接口封装为工具，供大模型工具调用
- Docker 打包并部署到云服务器