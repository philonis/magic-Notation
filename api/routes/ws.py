from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import asyncio

router = APIRouter()

# 存储活动的 WebSocket 连接
active_connections = []

class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
    
    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception:
                # 移除无效连接
                self.disconnect(connection)

manager = ConnectionManager()

@router.websocket("/notify")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket 通知端点"""
    await manager.connect(websocket)
    try:
        while True:
            # 保持连接活跃
            await asyncio.sleep(30)
            await websocket.send_json({"type": "ping"})
    except WebSocketDisconnect:
        manager.disconnect(websocket)

# 用于在任务完成时发送通知
def send_task_notification(task_id: str, status: str, result: dict = None):
    """发送任务状态通知"""
    message = {
        "type": "task_update",
        "task_id": task_id,
        "status": status,
        "result": result
    }
    # 异步发送通知
    asyncio.create_task(manager.broadcast(message))
