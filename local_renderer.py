# local_renderer.py
import requests
import base64
import os
from datetime import datetime

class LocalImageRenderer:
    def __init__(self, api_url="http://127.0.0.1:7860"):
        self.api_url = f"{api_url}/sdapi/v1/txt2img"

    def render_image(self, prompt: str, output_dir="output_images"):
        print("🎨 正在將 Prompt 傳送至本地端 Stable Diffusion 進行渲染...")
        
        # 確保輸出資料夾存在
        os.makedirs(output_dir, exist_ok=True)

        # 設定 Stable Diffusion 的生成參數 (對應你的視覺控制需求)
        payload = {
            "prompt": prompt,
            "negative_prompt": "ugly, blurry, low resolution, deformed, bad anatomy",
            "steps": 25,          # 運算步數 (品質)
            "cfg_scale": 7.0,     # Prompt 權重
            "width": 1024,        # 輸出寬度 (SDXL 建議解析度)
            "height": 576,        # 輸出高度 (16:9 電影比例)
            "sampler_name": "DPM++ 2M Karras" # 常用的高畫質採樣器
        }

        try:
            response = requests.post(self.api_url, json=payload)
            response.raise_for_status()
            
            # 解析回傳的 JSON 並取得 Base64 編碼的圖片
            result = response.json()
            image_b64 = result['images'][0]
            
            # 產生帶有時間戳記的檔名
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{output_dir}/synesthesia_{timestamp}.png"
            
            # 將 Base64 解碼並存成圖片檔
            with open(filename, "wb") as fh:
                fh.write(base64.b64decode(image_b64))
                
            print(f"✅ 渲染完成！圖片已儲存至: {filename}")
            return filename
            
        except requests.exceptions.ConnectionError:
            print("❌ 錯誤：無法連線至本地 API。請確認你的 Stable Diffusion WebUI 是否已加上 --api 參數啟動。")
        except Exception as e:
            print(f"❌ 渲染過程中發生錯誤: {e}")
            return None