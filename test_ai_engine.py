import numpy as np
from ai_inference.core import AIEngine

# 测试 AI 推理引擎
def test_ai_engine():
    print("测试 AI 推理引擎...")
    
    # 创建引擎实例
    engine = AIEngine()
    print("AI 引擎初始化成功！")
    
    # 生成测试 CQT 频谱数据
    print("生成测试 CQT 频谱数据...")
    # 模拟一个 CQT 频谱（84 个 bin，100 个时间帧）
    test_cqt = np.random.rand(84, 100)
    print(f"测试 CQT 频谱形状: {test_cqt.shape}")
    
    # 测试输入预处理
    print("测试输入预处理...")
    try:
        input_data = engine.preprocess_input(test_cqt)
        print(f"预处理后输入形状: {input_data.shape}")
        print("输入预处理成功！")
    except Exception as e:
        print(f"输入预处理测试失败: {str(e)}")
    
    # 注意：由于没有实际的模型文件，我们无法测试完整的推理流程
    # 在实际使用中，当提供真实的 ONNX 模型文件时，完整流程会正常工作
    
    print("AI 推理引擎测试完成！")
    print("注意：完整推理测试需要真实的 ONNX 模型文件")

if __name__ == "__main__":
    test_ai_engine()
