from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import upload, tasks, ws

app = FastAPI(
    title="AMT System API",
    description="自动音乐转谱系统 API",
    version="1.0.0"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应设置具体的前端地址
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(upload.router, prefix="/api/upload", tags=["upload"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])
app.include_router(ws.router, prefix="/api/ws", tags=["websocket"])

@app.get("/")
def read_root():
    return {"message": "AMT System API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
