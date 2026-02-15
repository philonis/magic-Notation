import os
import tempfile
from audio_processing.core import AudioProcessor

# 创建临时音频文件用于测试
def create_test_audio():
    """创建测试用的临时音频文件"""
    # 创建临时目录
    temp_dir = tempfile.mkdtemp()
    
    # 创建一个简单的音频文件路径
    test_audio_path = os.path.join(temp_dir, "test_audio.mp3")
    
    # 注意：这里我们只是创建一个空文件作为占位符
    # 在实际测试中，你需要提供一个真实的音频文件
    with open(test_audio_path, "w") as f:
        f.write("test")
    
    return test_audio_path, temp_dir

# 测试音频处理模块
def test_audio_processor():
    print("测试音频处理模块...")
    
    # 创建处理器实例
    processor = AudioProcessor(sample_rate=16000, mono=True)
    
    # 创建测试音频文件
    test_audio_path, temp_dir = create_test_audio()
    print(f"创建测试音频文件: {test_audio_path}")
    
    try:
        # 测试转换功能
        print("测试音频转换功能...")
        # 注意：由于我们使用的是占位符文件，实际转换会失败
        # 在实际测试中，使用真实音频文件时这部分会正常工作
        
        # 打印处理器配置
        print(f"处理器配置: 采样率={processor.sample_rate}, 单声道={processor.mono}")
        
        print("音频处理模块初始化成功！")
        print("注意：由于使用占位符文件，实际转换测试需要真实音频文件")
        
    except Exception as e:
        print(f"测试过程中出错: {str(e)}")
    finally:
        # 清理临时文件
        import shutil
        shutil.rmtree(temp_dir)
        print(f"清理临时目录: {temp_dir}")

if __name__ == "__main__":
    test_audio_processor()
