# Hello World Service (FastAPI)

A FastAPI-based Python server that exposes the greeting API contract with
route registration, request/response models, dependency injection, and
centralized exception handling.

## Files

- `app/main.py` - FastAPI application factory and entrypoint
- `app/routers/hello.py` - Greeting API routes
- `app/schemas.py` - Pydantic request/response models
- `app/services.py` - Business logic service
- `app/dependencies.py` - Injectable FastAPI dependencies
- `app/exceptions.py` - Custom exceptions and global handlers
- `tests/test_api.py` - API tests with `TestClient`
- `requirements.txt` - Project dependencies

## Installation

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## Usage

- `GET /` - Service information
- `GET /health` - Health check
- `GET /hello?name=FastAPI` - Greeting via query parameter
- `POST /hello` with JSON body `{"name": "FastAPI"}` - Greeting via request body

### Example

```bash
curl http://127.0.0.1:8000/hello?name=FastAPI
# {"message":"Hello, FastAPI!"}

curl -X POST http://127.0.0.1:8000/hello -H "Content-Type: application/json" -d '{"name":"Python"}'
# {"message":"Hello, Python!"}
```

## Run Tests

```bash
pytest
```
