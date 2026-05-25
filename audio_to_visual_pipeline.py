import librosa
import numpy as np
import google.generativeai as genai
import os

# ==========================================
# 模組 1: 音訊特徵提取器 (Audio Feature Extractor)
# ==========================================
class AudioAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path
        # 載入音檔，sr=None 保留原始採樣率
        self.y, self.sr = librosa.load(file_path, sr=None)
        
    def extract_features(self):
        print(f"🎵 正在分析音檔: {self.file_path} ...")
        
        # 1. 提取 BPM (節拍/速度)
        onset_env = librosa.onset.onset_strength(y=self.y, sr=self.sr)
        tempo, _ = librosa.beat.beat_track(onset_envelope=onset_env, sr=self.sr)
        bpm = tempo[0] if isinstance(tempo, np.ndarray) else tempo
        
        # 2. 提取頻譜質心 Spectral Centroid (代表音色的「明亮度」)
        cent = librosa.feature.spectral_centroid(y=self.y, sr=self.sr)
        avg_centroid = np.mean(cent)
        
        # 3. 提取 RMS 能量 (代表音軌的「爆發力/響度」)
        rms = librosa.feature.rms(y=self.y)
        avg_rms = np.mean(rms)
        
        return {
            "bpm": round(bpm, 2),
            "centroid": round(avg_centroid, 2),
            "energy": round(avg_rms, 4)
        }

# ==========================================
# 模組 2: 視覺參數映射器 (Visual Parameter Mapper)
# ==========================================
class VisualMapper:
    @staticmethod
    def map_features_to_visuals(features):
        visual_params = {
            "kinetic_energy": "",
            "color_temperature": "",
            "atmosphere": ""
        }
        
        # BPM 對應動態感 (Kinetic Energy)
        if features["bpm"] > 130:
            visual_params["kinetic_energy"] = "High speed, extreme motion blur, chaotic geometry, dynamic camera angle."
        elif features["bpm"] < 90:
            visual_params["kinetic_energy"] = "Stillness, slow motion, stable composition, deep focus."
        else:
            visual_params["kinetic_energy"] = "Steady rhythm, balanced composition, fluid motion."

        # 頻譜質心對應色溫與材質 (Color & Texture)
        if features["centroid"] > 2500: # 高頻偏多
            visual_params["color_temperature"] = "Cold tones, neon cyan and sharp electric blue, crystalline textures, glass."
        elif features["centroid"] < 1500: # 低頻偏多
            visual_params["color_temperature"] = "Warm tones, deep magenta, dark purple, heavy shadows, rusted metal, organic fur."
        else:
            visual_params["color_temperature"] = "Balanced cyberpunk neon palette, contrasting warm and cool lights."

        # RMS 能量對應環境氛圍 (Atmosphere)
        if features["energy"] > 0.15:
            visual_params["atmosphere"] = "Explosive lighting, high contrast, dense particles, rain-slicked surfaces."
        else:
            visual_params["atmosphere"] = "Foggy, ethereal, soft volumetric lighting, hazy atmosphere."

        return visual_params

# ==========================================
# 模組 3: 結構化 Prompt 生成器 (Prompt Synthesizer)
# ==========================================
class PromptGenerator:
    def __init__(self, api_key):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-pro')

    def generate_final_prompt(self, visual_params, base_subject="A biomechanical flying cat in Cyberpunk Kaohsiung harbor"):
        print("🧠 正在透過 LLM 擴寫最終生成指令...")
        
        system_prompt = f"""
        You are an expert AI Art Director. Your task is to combine the base subject with the specific audio-reactive visual parameters to create a highly detailed, 8k resolution Text-to-Image prompt.
        
        Base Subject: {base_subject}
        Kinetic Energy: {visual_params['kinetic_energy']}
        Color Theory: {visual_params['color_temperature']}
        Atmosphere: {visual_params['atmosphere']}
        
        Output ONLY the final image generation prompt in English. Make it cinematic and highly descriptive.
        """
        
        response = self.model.generate_content(system_prompt)
        return response.text.strip()

# ==========================================
# 執行主程式 (Main Execution)
# ==========================================
if __name__ == "__main__":
    # 替換成你要測試的音檔路徑與你的 Gemini API Key
    AUDIO_FILE = "test_audio.wav" 
    API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
    
    # 確保有測試音檔
    if not os.path.exists(AUDIO_FILE):
        print(f"⚠️ 找不到音檔 {AUDIO_FILE}，請先準備一首 WAV 或 MP3 格式的音樂。")
    else:
        # 1. 分析音訊
        analyzer = AudioAnalyzer(AUDIO_FILE)
        audio_data = analyzer.extract_features()
        print(f"📊 提取特徵完成: {audio_data}")
        
        # 2. 映射視覺參數
        mapper = VisualMapper()
        visual_data = mapper.map_features_to_visuals(audio_data)
        print(f"🎨 映射視覺參數: {visual_data}")
        
        # 3. 生成最終 Prompt
        if API_KEY != "YOUR_API_KEY_HERE":
            generator = PromptGenerator(API_KEY)
            final_prompt = generator.generate_final_prompt(visual_data)
            print("\n========================================")
            print("🚀 最終可用於生成圖片的 Prompt:")
            print("========================================")
            print(final_prompt)
        else:
            print("⚠️ 請設定你的 Gemini API Key 以啟用 Prompt 擴寫功能。")