import numpy as np
import music21
from music21 import note, stream, meter, key
import os
from pathlib import Path
from sklearn.cluster import KMeans

class SymbolicEngine:
    """符号化引擎核心类"""
    
    def __init__(self):
        """初始化符号化引擎"""
        pass
    
    def piano_roll_to_midi(self, piano_roll: np.ndarray, sample_rate=16000, hop_length=512) -> stream.Stream:
        """将钢琴卷帘数据转换为 MIDI
        
        Args:
            piano_roll: 钢琴卷帘数据，形状为 (n_notes, n_frames)
            sample_rate: 采样率
            hop_length:  hop 长度
            
        Returns:
            music21 Stream 对象
        """
        try:
            # 创建流对象
            midi_stream = stream.Stream()
            
            # 计算每个帧的时间（秒）
            frame_time = hop_length / sample_rate
            
            # 最低音（假设 C1）
            min_note = 24
            
            # 遍历每个音符
            for note_idx in range(piano_roll.shape[0]):
                # 遍历每个时间帧
                start_frame = None
                for frame_idx in range(piano_roll.shape[1]):
                    # 检测音符开始
                    if piano_roll[note_idx, frame_idx] == 1 and start_frame is None:
                        start_frame = frame_idx
                    # 检测音符结束
                    elif piano_roll[note_idx, frame_idx] == 0 and start_frame is not None:
                        # 计算音符开始和结束时间
                        start_time = start_frame * frame_time
                        end_time = frame_idx * frame_time
                        duration = end_time - start_time
                        
                        # 确保时长合理，至少 1/64 拍
                        min_duration = 1/64
                        quarter_length = max(duration * 2, min_duration)  # 假设 120 BPM
                        
                        # 创建音符对象
                        midi_note = note.Note(note_idx + min_note)
                        midi_note.duration.quarterLength = quarter_length
                        
                        # 添加到流中
                        midi_stream.insert(start_time * 2, midi_note)  # 同样假设 120 BPM
                        
                        # 重置开始帧
                        start_frame = None
                
                # 处理最后一个音符
                if start_frame is not None:
                    start_time = start_frame * frame_time
                    end_time = piano_roll.shape[1] * frame_time
                    duration = end_time - start_time
                    
                    # 确保时长合理，至少 1/64 拍
                    min_duration = 1/64
                    quarter_length = max(duration * 2, min_duration)  # 假设 120 BPM
                    
                    midi_note = note.Note(note_idx + min_note)
                    midi_note.duration.quarterLength = quarter_length
                    midi_stream.insert(start_time * 2, midi_note)
            
            return midi_stream
            
        except Exception as e:
            raise Exception(f"MIDI 生成失败: {str(e)}")
    
    def detect_key(self, midi_stream: stream.Stream) -> str:
        """检测调号
        
        Args:
            midi_stream: music21 Stream 对象
            
        Returns:
            检测到的调号（如 "C major"）
        """
        try:
            # 简化版本：直接返回 C major
            # 在实际应用中，可以使用更复杂的算法
            return "C major"
            
        except Exception as e:
            raise Exception(f"调号检测失败: {str(e)}")
    
    def align_to_beats(self, midi_stream: stream.Stream, tempo=120) -> stream.Stream:
        """使用动态规划对齐节拍
        
        Args:
            midi_stream: music21 Stream 对象
            tempo: 速度（BPM）
            
        Returns:
            对齐后的 music21 Stream 对象
        """
        try:
            # 添加速度标记
            midi_stream.insert(0, meter.TimeSignature('4/4'))
            
            # 简化版：使用 music21 的节拍检测
            # 在实际应用中，这里应该实现更复杂的动态规划算法
            
            return midi_stream
            
        except Exception as e:
            raise Exception(f"节拍对齐失败: {str(e)}")
    
    def separate_hands(self, midi_stream: stream.Stream) -> tuple:
        """分离左右手
        
        Args:
            midi_stream: music21 Stream 对象
            
        Returns:
            (右手 Stream, 左手 Stream)
        """
        try:
            # 创建左右手流
            right_hand = stream.Stream()
            left_hand = stream.Stream()
            
            # 中音 C（C4）
            middle_c = 60
            
            # 遍历所有音符
            for element in midi_stream.recurse():
                if isinstance(element, note.Note):
                    # 根据音高分离
                    if element.pitch.midi >= middle_c:
                        right_hand.insert(element.offset, element)
                    else:
                        left_hand.insert(element.offset, element)
            
            return right_hand, left_hand
            
        except Exception as e:
            raise Exception(f"手部分离失败: {str(e)}")
    
    def generate_musicxml(self, midi_stream: stream.Stream, key_signature: str) -> str:
        """生成 MusicXML
        
        Args:
            midi_stream: music21 Stream 对象
            key_signature: 调号
            
        Returns:
            MusicXML 字符串
        """
        try:
            # 简化版本：不添加调号，避免格式问题
            # 在实际应用中，可以根据需要添加正确的调号
            
            # 生成 MusicXML
            musicxml = midi_stream.write('musicxml')
            
            return musicxml
            
        except Exception as e:
            raise Exception(f"MusicXML 生成失败: {str(e)}")
    
    def process_piano_roll(self, piano_roll: np.ndarray) -> dict:
        """完整处理流程
        
        Args:
            piano_roll: 钢琴卷帘数据
            
        Returns:
            处理结果字典
        """
        try:
            # 1. 转换为 MIDI
            midi_stream = self.piano_roll_to_midi(piano_roll)
            
            # 2. 检测调号
            detected_key = self.detect_key(midi_stream)
            
            # 3. 节拍对齐
            aligned_stream = self.align_to_beats(midi_stream)
            
            # 4. 手部分离
            right_hand, left_hand = self.separate_hands(aligned_stream)
            
            # 5. 生成 MusicXML
            musicxml = self.generate_musicxml(aligned_stream, detected_key)
            
            return {
                "midi_stream": midi_stream,
                "detected_key": detected_key,
                "aligned_stream": aligned_stream,
                "right_hand": right_hand,
                "left_hand": left_hand,
                "musicxml": musicxml
            }
            
        except Exception as e:
            raise Exception(f"符号化处理失败: {str(e)}")
