from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import uuid
from pathlib import Path
from worker.tasks import transcribe_audio

router = APIRouter()

# 配置文件存储路径
import os
UPLOAD_DIR = Path(os.path.dirname(os.path.abspath(__file__))) / "../../storage"
UPLOAD_DIR.mkdir(exist_ok=True, parents=True)

@router.post("/audio")
async def upload_audio_file(file: UploadFile = File(...)):
    """上传音频文件并启动转谱任务"""
    try:
        # 验证文件类型
        allowed_extensions = {"mp3", "m4a", "wav", "flac", "ogg"}
        file_extension = file.filename.split(".")[-1].lower()
        
        if file_extension not in allowed_extensions:
            raise HTTPException(status_code=400, detail="不支持的文件类型")
        
        # 生成唯一文件名
        unique_filename = f"{uuid.uuid4()}.{file_extension}"
        file_path = UPLOAD_DIR / unique_filename
        
        # 保存文件
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # 启动转谱任务
        task = transcribe_audio.delay(str(file_path))
        
        return {
            "task_id": task.id,
            "filename": file.filename,
            "status": "任务已提交"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"上传失败: {str(e)}")
