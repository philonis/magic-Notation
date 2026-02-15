import librosa
import numpy as np
from pydub import AudioSegment
import os
from pathlib import Path

class AudioProcessor:
    """音频处理核心类"""
    
    def __init__(self, sample_rate=16000, mono=True):
        """初始化音频处理器
        
        Args:
            sample_rate: 目标采样率
            mono: 是否转换为单声道
        """
        self.sample_rate = sample_rate
        self.mono = mono
    
    def convert_to_wav(self, input_path: str, output_path: str = None) -> str:
        """将音频文件转换为 WAV 格式
        
        Args:
            input_path: 输入音频文件路径
            output_path: 输出 WAV 文件路径（可选）
            
        Returns:
            转换后的 WAV 文件路径
        """
        try:
            # 生成输出路径
            if output_path is None:
                base_path = Path(input_path)
                output_path = str(base_path.parent / f"{base_path.stem}.wav")
            
            # 使用 pydub 加载音频
            audio = AudioSegment.from_file(input_path)
            
            # 转换采样率和声道
            audio = audio.set_frame_rate(self.sample_rate)
            if self.mono:
                audio = audio.set_channels(1)
            
            # 导出为 WAV
            audio.export(output_path, format="wav")
            
            return output_path
            
        except Exception as e:
            raise Exception(f"音频转换失败: {str(e)}")
    
    def extract_cqt(self, audio_path: str, n_bins=84, bins_per_octave=12) -> np.ndarray:
        """提取 CQT 频谱
        
        Args:
            audio_path: 音频文件路径
            n_bins: CQT 频谱的 bin 数量
            bins_per_octave: 每八度的 bin 数量
            
        Returns:
            CQT 频谱数组
        """
        try:
            # 使用 librosa 加载音频
            y, sr = librosa.load(audio_path, sr=self.sample_rate, mono=self.mono)
            
            # 计算 CQT 频谱
            cqt = librosa.cqt(
                y, 
                sr=sr, 
                n_bins=n_bins, 
                bins_per_octave=bins_per_octave
            )
            
            # 转换为幅度谱
            cqt_mag = np.abs(cqt)
            
            return cqt_mag
            
        except Exception as e:
            raise Exception(f"CQT 提取失败: {str(e)}")
    
    def split_audio(self, audio_path: str, max_duration=300) -> list:
        """将长音频切片
        
        Args:
            audio_path: 音频文件路径
            max_duration: 最大切片时长（秒）
            
        Returns:
            切片文件路径列表
        """
        try:
            # 加载音频
            audio = AudioSegment.from_file(audio_path)
            total_duration = len(audio) / 1000  # 转换为秒
            
            # 如果音频长度小于最大时长，直接返回原文件
            if total_duration <= max_duration:
                return [audio_path]
            
            # 计算切片数量
            num_splits = int(total_duration / max_duration) + 1
            
            # 执行切片
            splits = []
            base_path = Path(audio_path)
            
            for i in range(num_splits):
                start_time = i * max_duration * 1000  # 转换为毫秒
                end_time = (i + 1) * max_duration * 1000
                
                # 处理最后一个切片
                if end_time > len(audio):
                    end_time = len(audio)
                
                # 提取切片
                split = audio[start_time:end_time]
                
                # 生成输出路径
                split_path = str(base_path.parent / f"{base_path.stem}_split{i}.wav")
                
                # 导出切片
                split.export(split_path, format="wav")
                splits.append(split_path)
            
            return splits
            
        except Exception as e:
            raise Exception(f"音频切片失败: {str(e)}")
    
    def process_audio(self, audio_path: str) -> dict:
        """完整音频处理流程
        
        Args:
            audio_path: 音频文件路径
            
        Returns:
            处理结果字典
        """
        try:
            # 1. 转换为 WAV
            wav_path = self.convert_to_wav(audio_path)
            
            # 2. 切片（如果需要）
            splits = self.split_audio(wav_path)
            
            # 3. 提取每个切片的 CQT
            cqt_results = []
            for split_path in splits:
                cqt = self.extract_cqt(split_path)
                cqt_results.append({
                    "path": split_path,
                    "cqt_shape": cqt.shape,
                    "cqt": cqt.tolist()  # 转换为列表以便序列化
                })
            
            return {
                "original_path": audio_path,
                "wav_path": wav_path,
                "splits": splits,
                "cqt_results": cqt_results
            }
            
        except Exception as e:
            raise Exception(f"音频处理失败: {str(e)}")
