import streamlit as st
import os
import time
from fetcher import YouTubeAudioFetcher
from analyzer import AudioAnalyzer
from mapper import VisualMapper
from generator import PromptGenerator

# ==========================================
# 網頁 UI 設定
# ==========================================
st.set_page_config(page_title="聯覺 AI 生成器", page_icon="🎵", layout="centered")

st.title("🎵 共感頻率：音訊轉視覺生成器")
st.markdown("來音樂的抽象情緒吧")

# ==========================================
# 側邊欄：設定 API Key
# ==========================================
with st.sidebar:
    st.header("⚙️ 系統設定")
    # 讓使用者可以在網頁上輸入 API Key，如果環境變數有設定就當作預設值
    api_key_input = "AIzaSyCs4jdPNeLfxqUUp8E05OAljK-dZgp0fN0"
    st.markdown("---")
    st.markdown("🛠️ **技術堆疊:**\n* `yt-dlp` (音訊擷取)\n* `librosa` (聲學分析)\n* `Gemini 2.5 Flash` (指令擴寫)")

# ==========================================
# 主畫面：使用者輸入區
# ==========================================
youtube_url = st.text_input("🔗 YouTube / YT Music 網址", placeholder="例如: https://www.youtube.com/watch?v=dQw4w9WgXcQ")
base_subject = st.text_input("🎨 基礎視覺主體 (Base Subject)", placeholder="A biomechanical flying cat in Cyberpunk Kaohsiung harbor")

# ==========================================
# 執行按鈕與管線邏輯
# ==========================================
if st.button("🚀 開始分析與生成 Prompt", use_container_width=True):
    
    # 檢查防呆
    if not youtube_url:
        st.warning("⚠️ 請先輸入 YouTube 網址！")
        st.stop()
    if not api_key_input:
        st.warning("⚠️ 請在左側欄位輸入 Gemini API Key！")
        st.stop()

    # 使用 st.status 創造酷炫的進度條體驗
    with st.status("啟動跨模態生成管線...", expanded=True) as status:
        TEMP_FILE_NAME = "yt_temp_audio"
        audio_path = None
        
        try:
            # Step 1: 下載
            st.write("🌐 1. 正在從 YouTube 擷取音訊...")
            audio_path = YouTubeAudioFetcher.download_audio(youtube_url, TEMP_FILE_NAME)
            if not audio_path or not os.path.exists(audio_path):
                raise Exception("無法獲取音訊資產，請檢查網址是否有效。")

            # Step 2: 分析
            st.write("🎵 2. 正在進行聲波特徵量化分析...")
            analyzer = AudioAnalyzer(audio_path)
            audio_features = analyzer.extract_features()
            
            # Step 3: 映射
            st.write("🎨 3. 正在映射視覺參數...")
            visual_params = VisualMapper.map_features_to_visuals(audio_features)
            
            # Step 4: 生成
            st.write("🧠 4. 正在呼叫 Gemini 模型轉譯視覺指令...")
            generator = PromptGenerator(api_key=api_key_input)
            final_prompt = generator.generate_final_prompt(visual_params, base_subject)
            
            if "❌ 呼叫 Gemini API 時發生錯誤" in final_prompt:
                raise Exception(final_prompt)

            status.update(label="✅ 管線執行完成！", state="complete", expanded=False)

        except Exception as e:
            status.update(label="❌ 執行失敗", state="error", expanded=True)
            st.error(f"錯誤詳情: {str(e)}")
            st.stop()
            
        finally:
            # Step 5: 清理暫存檔
            if audio_path and os.path.exists(audio_path):
                os.remove(audio_path)

    # ==========================================
    # 成果展示區
    # ==========================================
    st.divider()
    st.subheader("📊 數據分析結果")
    col1, col2, col3 = st.columns(3)
    col1.metric("BPM (節奏速度)", f"{audio_features['bpm']}")
    col2.metric("Centroid (音色明暗)", f"{audio_features['centroid']}")
    col3.metric("Energy (能量爆發)", f"{audio_features['energy']:.4f}")

    st.subheader("🔥 最終生成 Prompt")
    st.info("你可以直接點擊下方框框右上角的「複製」按鈕，貼到 Nano Banana 或 Midjourney 中！")
    # 使用 text_area 讓使用者方便複製
    st.text_area("Prompt", value=final_prompt, height=250, label_visibility="collapsed")

    st.divider() # 加上一條分隔線讓排版更乾淨
    image_path = "Gemini_Generated_Image_5iu3qz5iu3qz5iu3.png" 
    
    if os.path.exists(image_path):
        # use_container_width=True 會讓圖片自動縮放，適應網頁寬度，在手機上看也很漂亮
        st.image(image_path, use_container_width=True)
    else:
        # 如果找不到圖片，顯示一個友善的提示框，避免網頁報錯崩潰
        st.info(f"💡 提示：將圖片放入資料夾並命名為 `{image_path}`，即可在此處顯示圖片。")