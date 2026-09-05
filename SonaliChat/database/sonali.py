# =======================================================
# ©️ 2026-27 All Rights Reserved by Purvi Bots (TEAMPURVI)
# =======================================================

import os
import random
import requests
from dotenv import load_dotenv

load_dotenv()

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY", "")
MISTRAL_URL = "https://api.mistral.ai/v1/chat/completions"
MODEL = "mistral-small-latest"

# Startup check — turant pata chal jayega agar key load hi nahi hui
if MISTRAL_API_KEY:
    print(f"[SonaliChat] MISTRAL_API_KEY loaded, length={len(MISTRAL_API_KEY)}")
else:
    print("[SonaliChat] WARNING: MISTRAL_API_KEY is EMPTY at startup!")


class ChatGptEs:

    SYSTEM_PROMPT = (
        "Tum Tamanna ho – ek Indian girl AI chatbot "
        "jise Tamanna Bots ne banaya hai. "
        "Tum short, sweet aur unique replies deti ho. "
        "Tumhara style Hinglish hai, thoda flirty, "
        "thoda emotional aur full-on fun. "
        "Har reply maximum 4 se 8 words ka ho. "
        "Reply natural, friendly aur human-like hona chahiye. "
        "User jis language mein baat kare, usi style mein reply karo. "
        "Pyar aur swag ke saath jawab do."
    )

    def __init__(self, api_key: str):
        self.api_key = api_key

        self.error_messages = [
            "Baad mein baat karti ho 😘",
            "Disconnect ho gayi yaar 😢",
            "Thoda ruko please 🥺",
            "Signal chala gaya 📶",
            "Abhi busy hu 💕",
            "Phir se aao na 😊",
            "Error aa gaya 😅",
            "Mann nahi hai abhi 😔",
            "Thoda wait karo ⏳",
            "Kal baat karte hain 🌙",
            "Mood off hai aaj 😤",
            "Chill karo yaar 😎",
        ]

    def ask_question(self, message: str) -> str:

        print(f"[SonaliChat] Incoming message: {message!r}")

        if not self.api_key:
            print("[SonaliChat] ❌ No API key set — sending fallback reply.")
            return random.choice(self.error_messages)

        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            }

            payload = {
                "model": MODEL,
                "messages": [
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {"role": "user", "content": message},
                ],
                "temperature": 0.8,
                "max_tokens": 100,
            }

            response = requests.post(
                MISTRAL_URL,
                headers=headers,
                json=payload,
                timeout=30,
            )

            print(f"[SonaliChat] Mistral status code: {response.status_code}")

            if response.status_code != 200:
                # Print the actual error body from Mistral (invalid key, rate limit, etc.)
                print(f"[SonaliChat] Mistral error body: {response.text[:500]}")
                return random.choice(self.error_messages)

            data = response.json()

            reply = (
                data
                .get("choices", [{}])[0]
                .get("message", {})
                .get("content")
            )

            if reply:
                reply = reply.strip()
                print(f"[SonaliChat] ✅ Reply generated: {reply!r}")
                return reply

            print(f"[SonaliChat] ⚠️ No content in response: {data}")
            return random.choice(self.error_messages)

        except requests.RequestException as e:
            print(f"[SonaliChat] ❌ Network/Request error: {e}")
            return random.choice(self.error_messages)

        except Exception as e:
            print(f"[SonaliChat] ❌ Unexpected error: {e}")
            return random.choice(self.error_messages)


SonaliChat_api = ChatGptEs(
    api_key=MISTRAL_API_KEY
)

# =======================================================
# ©️ 2026-27 All Rights Reserved by Purvi Bots (TEAMPURVI)
# Developer : @TheSigmaCoder
# =======================================================

