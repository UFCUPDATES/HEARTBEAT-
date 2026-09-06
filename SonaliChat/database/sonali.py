# =======================================================
# ©️ 2026-27 All Rights Reserved by Purvi Bots (TEAMPURVI)
# =======================================================

import os
import time
import random
import traceback
import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"

print("[SonaliChat] sonali.py VERSION = v4-groq-debug")

if GROQ_API_KEY:
    masked = GROQ_API_KEY[:4] + "..." + GROQ_API_KEY[-4:] if len(GROQ_API_KEY) > 8 else "***"
    print(f"[SonaliChat] GROQ_API_KEY loaded, length={len(GROQ_API_KEY)}, key={masked}")
else:
    print("[SonaliChat] WARNING: GROQ_API_KEY is EMPTY at startup!")


class ChatGptEs:

    SYSTEM_PROMPT = (
        "Tum Tamanna ho – ek Indian girl AI chatbot "
        "jise Tamanna Bots ne banaya hai. "
        "Tum short, sweet aur unique replies deti ho. "
        "Tumhara style Hinglish hai, thoda flirty, "
        "thoda emotional aur full-on fun. "
        "Har reply maximum 6 se 12 words ka ho. "
        "Reply natural, friendly aur human-like hona chahiye. "
        "Har baar user ke exact message ke content ke hisaab se "
        "reply do — generic ya ghisa-pita jawab mat do. "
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

    def _call_groq(self, message: str):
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
            "temperature": 0.9,
            "max_tokens": 120,
        }
        return requests.post(GROQ_URL, headers=headers, json=payload, timeout=30)

    def ask_question(self, message: str, chat_id=None) -> str:
        print(f"[SonaliChat] Incoming message (chat={chat_id}): {message!r}")

        if not self.api_key:
            print("[SonaliChat] ❌ No API key set — sending fallback reply.")
            return random.choice(self.error_messages)

        for attempt in range(2):
            try:
                response = self._call_groq(message)
                print(f"[SonaliChat] Groq status code: {response.status_code}")

                if response.status_code == 429:
                    print(f"[SonaliChat] ⏳ Rate limited (429): {response.text[:300]}")
                    if attempt == 0:
                        time.sleep(2)
                        continue
                    print("[SonaliChat] ❌ Still rate-limited after retry — using fallback.")
                    return random.choice(self.error_messages)

                if response.status_code != 200:
                    print(f"[SonaliChat] Groq error body: {response.text[:500]}")
                    return random.choice(self.error_messages)

                data = response.json()
                reply = (
                    data.get("choices", [{}])[0]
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
                traceback.print_exc()
                return random.choice(self.error_messages)

        return random.choice(self.error_messages)


SonaliChat_api = ChatGptEs(
    api_key=GROQ_API_KEY
)

# =======================================================
# ©️ 2026-27 All Rights Reserved by Purvi Bots (TEAMPURVI)
# Developer : @TheSigmaCoder
# =======================================================
