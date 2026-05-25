# analyzer.py
import librosa
import numpy as np

class AudioAnalyzer:
    def __init__(self, file_path: str):
        self.file_path = file_path
        # 載入音檔，sr=None 保留原始採樣率
        self.y, self.sr = librosa.load(file_path, sr=None)
        
    def extract_features(self) -> dict:
        """
        進行聲波特徵量化分析，提取 BPM、頻譜質心與 RMS 能量
        """
        print("🎵 正在進行聲波特徵量化分析...")
        
        # 1. 提取 BPM
        onset_env = librosa.onset.onset_strength(y=self.y, sr=self.sr)
        tempo, _ = librosa.beat.beat_track(onset_envelope=onset_env, sr=self.sr)
        bpm = tempo[0] if isinstance(tempo, np.ndarray) else tempo
        
        # 2. 提取頻譜質心 (Spectral Centroid) -> 代表音色明暗
        cent = librosa.feature.spectral_centroid(y=self.y, sr=self.sr)
        avg_centroid = np.mean(cent)
        
        # 3. 提取 RMS 能量 -> 代表響度與爆發力
        rms = librosa.feature.rms(y=self.y)
        avg_rms = np.mean(rms)
        
        return {
            "bpm": round(bpm, 2),
            "centroid": round(avg_centroid, 2),
            "energy": round(avg_rms, 4)
        }