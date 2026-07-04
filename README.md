# Hello World 服务（FastAPI）

一个基于 FastAPI 的 Python 服务，提供 greeting API 接口，包含路由注册、请求/响应模型、依赖注入以及统一异常处理。

## 文件说明

- `app/main.py` - FastAPI 应用工厂与入口
- `app/routers/hello.py` - Greeting API 路由
- `app/schemas.py` - Pydantic 请求/响应模型
- `app/services.py` - 业务逻辑服务
- `app/dependencies.py` - 可注入的 FastAPI 依赖
- `app/exceptions.py` - 自定义异常与全局异常处理
- `tests/test_api.py` - 使用 `TestClient` 编写的 API 测试
- `requirements.txt` - 项目依赖

## 安装

创建并激活虚拟环境，然后安装依赖：

```bash
python -m venv .venv
source .venv/bin/activate  # Windows 系统请使用：.venv\Scripts\activate
pip install -r requirements.txt
```

## 运行服务

```bash
uvicorn app.main:app --reload
```

API 将在 `http://127.0.0.1:8000` 提供服务。

## 使用方式

- `GET /` - 服务信息
- `GET /health` - 健康检查
- `GET /hello?name=FastAPI` - 通过查询参数获取问候
- `POST /hello` 并携带 JSON 请求体 `{"name": "FastAPI"}` - 通过请求体获取问候

### 示例

```bash
curl http://127.0.0.1:8000/hello?name=FastAPI
# {"message":"Hello, FastAPI!"}

curl -X POST http://127.0.0.1:8000/hello -H "Content-Type: application/json" -d '{"name":"Python"}'
# {"message":"Hello, Python!"}
```

## 运行测试

```bash
pytest
```
