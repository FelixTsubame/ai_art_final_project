# main.py
import os
from fetcher import YouTubeAudioFetcher
from analyzer import AudioAnalyzer
from mapper import VisualMapper
from generator import PromptGenerator
# from local_renderer import LocalImageRenderer

def run_pipeline(youtube_url: str, base_subject: str):
    # 從環境變數或直接設定取得 Gemini API Key
    API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
    TEMP_FILE_NAME = "yt_temp_audio"

    print("🚀 === 啟動音訊轉視覺生成管線 ===")
    
    # Step 1: 下載 YouTube 音訊
    audio_path = YouTubeAudioFetcher.download_audio(youtube_url, TEMP_FILE_NAME)
    
    if not audio_path or not os.path.exists(audio_path):
        print("❌ 管線終止：無法獲取音訊資產。")
        return

    try:
        # Step 2: 聲學特徵分析
        analyzer = AudioAnalyzer(audio_path)
        audio_features = analyzer.extract_features()
        print(f"📊 提取特徵成功: {audio_features}")
        
        # Step 3: 映射視覺參數
        visual_params = VisualMapper.map_features_to_visuals(audio_features)
        print(f"🎨 視覺參數映射成功: {visual_params}")
        
        # Step 4: 透過 LLM 生成最終生圖 Prompt
        if API_KEY != "YOUR_API_KEY_HERE":
            generator = PromptGenerator(API_KEY)
            final_prompt = generator.generate_final_prompt(visual_params, base_subject)
            
            print("\n==================================================")
            print("🔥 最終可用於生圖模型 (如 Nano Banana 2) 的 Prompt:")
            print("==================================================")
            print(final_prompt)
            print("==================================================\n")

            # renderer = LocalImageRenderer()
            # # 這裡可以直接把 Gemini 寫好的 final_prompt 丟進去！
            # renderer.render_image(prompt=final_prompt)
        else:
            print("\n⚠️ 提示：未偵測到有效的 API Key，請設定 GEMINI_API_KEY 以啟用 Prompt 擴寫。")

    finally:
        # Step 5: 無論成功或失敗，都清理暫存音檔確保硬碟空間
        if os.path.exists(audio_path):
            os.remove(audio_path)
            print("🧹 系統提示：已自動清除暫存音檔資產。")

if __name__ == "__main__":
    # 測試設定：你可以自由更換你想實驗的 YouTube 連結與主體描述
    TARGET_URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ" 
    SUBJECT = "A biomechanical flying cat in Cyberpunk Kaohsiung harbor"
    
    run_pipeline(TARGET_URL, SUBJECT)