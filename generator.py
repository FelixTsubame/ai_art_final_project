# generator.py
import os
from google import genai
from google.genai import types

class PromptGenerator:
    def __init__(self, api_key: str):
        # 使用新版 SDK 的 Client 寫法
        self.client = genai.Client(api_key=api_key)
        # 更新為最新支援的模型名稱
        self.model_name = 'gemini-2.5-flash'

    def generate_final_prompt(self, visual_params: dict, base_subject: str = "A biomechanical flying cat in Cyberpunk Kaohsiung harbor") -> str:
        """
        引導 LLM 轉譯聯覺視覺指令，輸出最終生圖 Prompt
        """
        print("🧠 正在透過 LLM 轉譯聯覺視覺指令...")
        
        system_prompt = f"""
        You are an expert AI Art Director. Your task is to combine the base subject with the specific audio-reactive visual parameters to create a highly detailed, 8k resolution Text-to-Image prompt.
        
        Base Subject: {base_subject}
        Kinetic Energy: {visual_params['kinetic_energy']}
        Color Theory: {visual_params['color_temperature']}
        Atmosphere: {visual_params['atmosphere']}
        
        Output ONLY the final image generation prompt in English. Make it cinematic and highly descriptive.
        """
        
        try:
            # 新版 SDK 的呼叫方式
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=system_prompt,
                config=types.GenerateContentConfig(
                    temperature=0.7, # 稍微給予 AI 創意空間
                )
            )
            return response.text.strip()
            
        except Exception as e:
            return f"❌ 呼叫 Gemini API 時發生錯誤: {e}"