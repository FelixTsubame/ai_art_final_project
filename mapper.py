# mapper.py

class VisualMapper:
    @staticmethod
    def map_features_to_visuals(features: dict) -> dict:
        """
        將音訊特徵數值動態映射至視覺參數描述
        """
        visual_params = {"kinetic_energy": "", "color_temperature": "", "atmosphere": ""}
        
        # 1. BPM 對應動態感 (Kinetic Energy)
        if features["bpm"] > 130:
            visual_params["kinetic_energy"] = "High speed, extreme motion blur, chaotic geometry, dynamic camera angle."
        elif features["bpm"] < 90:
            visual_params["kinetic_energy"] = "Stillness, slow motion, stable composition, deep focus."
        else:
            visual_params["kinetic_energy"] = "Steady rhythm, balanced composition, fluid motion."

        # 2. 頻譜質心對應色溫與材質 (Color & Texture)
        if features["centroid"] > 2500:
            visual_params["color_temperature"] = "Cold tones, neon cyan and sharp electric blue, crystalline textures, glass."
        elif features["centroid"] < 1500:
            visual_params["color_temperature"] = "Warm tones, deep magenta, dark purple, heavy shadows, rusted metal, organic fur."
        else:
            visual_params["color_temperature"] = "Balanced cyberpunk neon palette, contrasting warm and cool lights."

        # 3. RMS 能量對應環境氛圍 (Atmosphere)
        if features["energy"] > 0.15:
            visual_params["atmosphere"] = "Explosive lighting, high contrast, dense particles, rain-slicked surfaces."
        else:
            visual_params["atmosphere"] = "Foggy, ethereal, soft volumetric lighting, hazy atmosphere."

        return visual_params