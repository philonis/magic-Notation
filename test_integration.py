import os
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 测试系统集成
def test_system_integration():
    print("测试系统集成...")
    
    # 测试模块导入
    print("测试模块导入...")
    
    try:
        # 测试 API 模块
        from api.app import app
        print("✓ API 模块导入成功")
        
        # 测试音频处理模块
        from audio_processing.core import AudioProcessor
        print("✓ 音频处理模块导入成功")
        
        # 测试 AI 推理引擎
        from ai_inference.core import AIEngine
        print("✓ AI 推理引擎导入成功")
        
        # 测试符号化引擎
        from symbolic_engine.core import SymbolicEngine
        print("✓ 符号化引擎导入成功")
        
        # 测试任务队列
        from worker.tasks import transcribe_audio
        print("✓ 任务队列模块导入成功")
        
        print("所有模块导入测试成功！")
        
    except ImportError as e:
        print(f"✗ 模块导入失败: {str(e)}")
        return False
    
    # 测试模块初始化
    print("\n测试模块初始化...")
    
    try:
        # 测试音频处理器
        audio_processor = AudioProcessor()
        print("✓ 音频处理器初始化成功")
        
        # 测试 AI 引擎
        ai_engine = AIEngine()
        print("✓ AI 引擎初始化成功")
        
        # 测试符号化引擎
        symbolic_engine = SymbolicEngine()
        print("✓ 符号化引擎初始化成功")
        
        print("所有模块初始化测试成功！")
        
    except Exception as e:
        print(f"✗ 模块初始化失败: {str(e)}")
        return False
    
    # 测试目录结构
    print("\n测试目录结构...")
    
    required_dirs = [
        "api",
        "worker",
        "audio_processing",
        "ai_inference",
        "symbolic_engine",
        "frontend",
        "storage"
    ]
    
    all_dirs_exist = True
    for dir_name in required_dirs:
        if os.path.exists(dir_name):
            print(f"✓ 目录 {dir_name} 存在")
        else:
            print(f"✗ 目录 {dir_name} 不存在")
            all_dirs_exist = False
    
    if not all_dirs_exist:
        return False
    
    # 测试前端文件
    print("\n测试前端文件...")
    frontend_files = [
        "frontend/public/index.html"
    ]
    
    all_frontend_files_exist = True
    for file_path in frontend_files:
        if os.path.exists(file_path):
            print(f"✓ 前端文件 {file_path} 存在")
        else:
            print(f"✗ 前端文件 {file_path} 不存在")
            all_frontend_files_exist = False
    
    if not all_frontend_files_exist:
        return False
    
    print("\n系统集成测试完成！")
    print("所有必要的模块和文件都已就绪。")
    print("注意：由于 Redis 服务器没有安装，任务队列系统在实际运行时可能无法正常工作。")
    print("在生产环境中，需要确保 Redis 服务器正常运行。")
    
    return True

if __name__ == "__main__":
    success = test_system_integration()
    if success:
        print("\n🎉 系统集成测试通过！")
    else:
        print("\n❌ 系统集成测试失败！")
        sys.exit(1)
