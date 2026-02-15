import onnxruntime as ort
import numpy as np
from pathlib import Path

class AIEngine:
    """AI 推理引擎核心类"""
    
    def __init__(self, model_path: str = None):
        """初始化 AI 引擎
        
        Args:
            model_path: ONNX 模型文件路径
        """
        self.model_path = model_path
        self.session = None
        self.input_name = None
        self.output_name = None
        
        if model_path:
            self.load_model(model_path)
    
    def load_model(self, model_path: str):
        """加载 ONNX 模型
        
        Args:
            model_path: ONNX 模型文件路径
        """
        try:
            # 检查模型文件是否存在
            model_path = Path(model_path)
            if not model_path.exists():
                raise Exception(f"模型文件不存在: {model_path}")
            
            # 创建推理会话
            self.session = ort.InferenceSession(str(model_path))
            
            # 获取输入输出名称
            self.input_name = self.session.get_inputs()[0].name
            self.output_name = self.session.get_outputs()[0].name
            
            print(f"模型加载成功: {model_path}")
            print(f"输入名称: {self.input_name}")
            print(f"输出名称: {self.output_name}")
            
        except Exception as e:
            raise Exception(f"模型加载失败: {str(e)}")
    
    def preprocess_input(self, cqt_spectrum: np.ndarray) -> np.ndarray:
        """预处理输入数据
        
        Args:
            cqt_spectrum: CQT 频谱数组
            
        Returns:
            预处理后的输入数据
        """
        try:
            # 扩展维度，添加批次维度
            input_data = np.expand_dims(cqt_spectrum, axis=0)
            
            # 添加通道维度（如果需要）
            input_data = np.expand_dims(input_data, axis=0)
            
            # 转换为 float32
            input_data = input_data.astype(np.float32)
            
            return input_data
            
        except Exception as e:
            raise Exception(f"输入预处理失败: {str(e)}")
    
    def infer(self, input_data: np.ndarray) -> np.ndarray:
        """执行模型推理
        
        Args:
            input_data: 预处理后的输入数据
            
        Returns:
            模型输出结果
        """
        try:
            if self.session is None:
                raise Exception("模型未加载")
            
            # 执行推理
            output = self.session.run([self.output_name], {self.input_name: input_data})
            
            return output[0]
            
        except Exception as e:
            raise Exception(f"模型推理失败: {str(e)}")
    
    def postprocess_output(self, output: np.ndarray) -> np.ndarray:
        """后处理输出结果
        
        Args:
            output: 模型输出结果
            
        Returns:
            后处理后的结果
        """
        try:
            # 移除批次维度
            output = np.squeeze(output, axis=0)
            
            # 转换为二值化的音符矩阵（根据阈值）
            threshold = 0.5
            piano_roll = (output > threshold).astype(np.int32)
            
            return piano_roll
            
        except Exception as e:
            raise Exception(f"输出后处理失败: {str(e)}")
    
    def process_spectrum(self, cqt_spectrum: np.ndarray) -> np.ndarray:
        """完整处理流程
        
        Args:
            cqt_spectrum: CQT 频谱数组
            
        Returns:
            处理后的钢琴卷帘数据
        """
        try:
            # 预处理输入
            input_data = self.preprocess_input(cqt_spectrum)
            
            # 执行推理
            output = self.infer(input_data)
            
            # 后处理输出
            piano_roll = self.postprocess_output(output)
            
            return piano_roll
            
        except Exception as e:
            raise Exception(f"频谱处理失败: {str(e)}")
    
    def process_audio_splits(self, splits: list) -> list:
        """处理多个音频切片
        
        Args:
            splits: 音频切片列表，每个元素包含切片路径和 CQT 频谱
            
        Returns:
            每个切片的处理结果列表
        """
        try:
            results = []
            
            for split in splits:
                # 假设 split 是一个字典，包含 'cqt' 键
                if 'cqt' in split:
                    cqt_spectrum = np.array(split['cqt'])
                    piano_roll = self.process_spectrum(cqt_spectrum)
                    
                    results.append({
                        "path": split.get('path', ''),
                        "piano_roll": piano_roll.tolist(),
                        "piano_roll_shape": piano_roll.shape
                    })
            
            return results
            
        except Exception as e:
            raise Exception(f"处理音频切片失败: {str(e)}")
