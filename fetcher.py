# fetcher.py
import yt_dlp
import os

class YouTubeAudioFetcher:
    @staticmethod
    def download_audio(youtube_url: str, output_filename: str = "yt_temp_audio") -> str:
        """
        從 YouTube 或 YouTube Music 網址擷取音訊並轉為 WAV 格式
        """
        print(f"🌐 正在從 YouTube 擷取音訊: {youtube_url} ...")
        
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': f'{output_filename}',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'wav',
                'preferredquality': '192',
            }],
            'quiet': True,
            'no_warnings': True
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([youtube_url])
            print("✅ 下載與轉檔完成！")
            return f"{output_filename}.wav"
        except Exception as e:
            print(f"❌ YouTube 下載失敗: {e}")
            return None