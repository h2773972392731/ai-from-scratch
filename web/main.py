# 后端程序如何对外提供 API，通过 Python 实际开发一个 API

# 启动后端服务
# uvicorn main:app --host 0.0.0.0 --port 8000

# 外部客户端调用 API
# curl http://127.0.0.1:8001/api/photos

# ‌Uvicorn 和 Gunicorn 是两种不同类型的 Python Web 服务器，核心区别在于协议支持：
# Uvicorn  是 ASGI 服务器，专为异步框架（如 FastAPI、Starlette）设计
# Gunicorn 是 WSGI 服务器，适合同步框架（如 Flask、Django）

from fastapi import FastAPI

app = FastAPI()

@app.get("/api/photos")
def get_photos():
    return [
        {"id": 1001, "filename": "IMG_9010.jpg"},
        {"id": 1002, "filename": "IMG_9011.jpg"}
    ]

@app.get("/api/photos/{photo_id}")
def get_photo(photo_id: int):
    return {
        "id": photo_id,
        "filename": "IMG_9010.jpg"
    }

@app.post("/api/photos")
def create_photo(photo: dict):
    return {
        "message": "收到新增照片请求",
        "data": photo
    }