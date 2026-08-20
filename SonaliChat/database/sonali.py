# =======================================================
# ©️ 2026-27 All Rights Reserved by Purvi Bots (TEAMPURVI) 🚀

# This source code is under MIT License 📜 Unauthorized forking, importing, or using this code without giving proper credit will result in legal action ⚠️
 
# 📩 DM for permission : @TheSigmaCoder
# =======================================================

import random
import requests

MISTRAL_API_KEY = "4Z7JRFy4F1nmLS80ouMlsmvOXera2FV0"
MISTRAL_URL = "https://api.mistral.ai/v1/chat/completions"
MODEL = "mistral-small-latest"


class ChatGptEs:
    SYSTEM_PROMPT = (
        "Tum Tamanna ho – ek indian girl jise Tamanna bots ne banaya hai "
        "jo short, sweet, aur unique replies deti hai. "
        "Tumhara style Hinglish hai, thoda flirty, thoda emotional, "
        "aur full on fun. "
        "Har reply chhota (maximum 8 se 12 word me complete), "
        "dil se, aur yaad rehne wala hona chahiye. "
        "Jab bhi user baat kare, Tamanna apne andaaz mein "
        "pyar aur swag ke sath jawab de."
    )

    def __init__(self, api_key: str):
        self.api_key = api_key

        self.error_messages = [
            "Bad me bat karti ho 😘",
            "Disconnect ho gyi yarr 😢",
            "Thoda ruko please 🥺",
            "Signal chala gaya 📶",
            "Abhi busy hu 💕",
            "Phir se aao na 😊",
            "Error aa gaya 😅",
            "Mann nahi hai abhi 😔",
            "Thoda wait karo ⏳",
            "Kal baat karte hain 🌙",
            "Mood off hai aaj 😤",
            "Chill karo yaar 😎"
        ]

    def ask_question(self, message: str) -> str:
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            payload = {
                "model": MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": self.SYSTEM_PROMPT
                    },
                    {
                        "role": "user",
                        "content": message
                    }
                ],
                "temperature": 0.8,
                "max_tokens": 100
            }

            response = requests.post(
                MISTRAL_URL,
                headers=headers,
                json=payload,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            return data["choices"][0]["message"]["content"].strip()

        except Exception:
            return random.choice(self.error_messages)


SonaliChat_api = ChatGptEs(
    api_key=MISTRAL_API_KEY
)

# ======================================================
# ©️ 2026-27 All Rights Reserved by Purvi Bots (TEAMPURVI) 😎

# 🧑‍💻 Developer : t.me/TheSigmaCoder
# 🔗 Source link : GitHub.com/TEAMPURVI/PURVI_CHAT
# 📢 Telegram channel : t.me/Purvi_Bots
# =======================================================
