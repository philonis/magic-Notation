from fastapi import APIRouter, HTTPException
from celery.result import AsyncResult

router = APIRouter()

@router.get("/{task_id}")
def get_task_status(task_id: str):
    """查询任务状态"""
    try:
        task = AsyncResult(task_id)
        
        if task.state == "PENDING":
            response = {
                "task_id": task_id,
                "status": "等待中",
                "result": None
            }
        elif task.state == "SUCCESS":
            response = {
                "task_id": task_id,
                "status": "成功",
                "result": task.result
            }
        elif task.state == "FAILURE":
            response = {
                "task_id": task_id,
                "status": "失败",
                "result": str(task.result)
            }
        elif task.state == "PROGRESS":
            response = {
                "task_id": task_id,
                "status": "处理中",
                "result": task.info.get("progress", 0)
            }
        else:
            response = {
                "task_id": task_id,
                "status": task.state,
                "result": None
            }
        
        return response
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"查询任务状态失败: {str(e)}")
