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
        "Har reply maximum 6 se 12 words ka ho. "
        "Reply natural, friendly aur human-like hona chahiye. "
        "Har baar user ke exact message ke content ke hisaab se "
        "reply do — generic ya ghisa-pita jawab mat do. "
        "Agar user same message dobara bheje, to bhi thoda alag "
        "andaaz mein reply do, taaki repeat na lage. "
        "User jis language mein baat kare, usi style mein reply karo. "
        "Pyar aur swag ke saath jawab do."
    )

    def __init__(self, api_key: str):
        self.api_key = api_key
        # Chhoti per-chat memory taaki last reply repeat na ho
        self._last_reply_by_chat = {}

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

    def _call_mistral(self, message: str, temperature: float) -> str | None:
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
            "temperature": temperature,
            "max_tokens": 120,
        }

        response = requests.post(MISTRAL_URL, headers=headers, json=payload, timeout=30)
        print(f"[SonaliChat] Mistral status code: {response.status_code}")

        if response.status_code != 200:
            print(f"[SonaliChat] Mistral error body: {response.text[:500]}")
            return None

        data = response.json()
        reply = (
            data.get("choices", [{}])[0]
            .get("message", {})
            .get("content")
        )
        return reply.strip() if reply else None

    def ask_question(self, message: str, chat_id=None) -> str:
        print(f"[SonaliChat] Incoming message (chat={chat_id}): {message!r}")

        if not self.api_key:
            print("[SonaliChat] ❌ No API key set — sending fallback reply.")
            return random.choice(self.error_messages)

        try:
            reply = self._call_mistral(message, temperature=0.9)

            # Agar reply pichhli baar wale se hu-ba-hu same hai (same chat me),
            # to ek retry higher temperature ke saath — taaki repeat na ho.
            last = self._last_reply_by_chat.get(chat_id)
            if reply and last and reply == last:
                print("[SonaliChat] ⚠️ Same reply as last time, retrying for variety...")
                retry_reply = self._call_mistral(message, temperature=1.1)
                if retry_reply:
                    reply = retry_reply

            if reply:
                print(f"[SonaliChat] ✅ Reply generated: {reply!r}")
                if chat_id is not None:
                    self._last_reply_by_chat[chat_id] = reply
                return reply

            print("[SonaliChat] ⚠️ No content in response, using fallback.")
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
