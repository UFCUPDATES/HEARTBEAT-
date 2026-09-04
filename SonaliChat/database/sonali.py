# =======================================================
# ©️ 2026-27 All Rights Reserved by Purvi Bots (TEAMPURVI)
# Direct Mistral API Reply System
# =======================================================

import os
import random
import requests
from dotenv import load_dotenv

load_dotenv()


# =======================================================
# MISTRAL CONFIG
# =======================================================

MISTRAL_API_KEY = os.getenv("Zh7ihiQg7dxe796BIBZ1qGcG9srelQBH")

MISTRAL_URL = "https://api.mistral.ai/v1/chat/completions"

MODEL = "mistral-small-latest"


# =======================================================
# CHATBOT
# =======================================================

class ChatGptEs:

    SYSTEM_PROMPT = (
        "Tum Tamanna ho – ek Indian girl AI chatbot "
        "jise Tamanna Bots ne banaya hai. "
        "Tum short, sweet aur unique replies deti ho. "
        "Tumhara style Hinglish hai, thoda flirty, "
        "thoda emotional aur full-on fun. "
        "Har reply maximum 8 se 12 words ka ho. "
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

    # ===================================================
    # API REQUEST
    # ===================================================

    def ask_question(self, message: str) -> str:

        if not self.api_key:
            print(
                "[ERROR] MISTRAL_API_KEY "
                "environment variable missing."
            )

            return random.choice(
                self.error_messages
            )

        if not message:
            return random.choice(
                self.error_messages
            )

        message = str(message).strip()

        if not message:
            return random.choice(
                self.error_messages
            )

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": self.SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": message,
                },
            ],
            "temperature": 0.8,
            "max_tokens": 100,
        }

        try:

            response = requests.post(
                MISTRAL_URL,
                headers=headers,
                json=payload,
                timeout=30,
            )

            # -------------------------------------------
            # HTTP ERROR
            # -------------------------------------------

            if response.status_code != 200:

                print(
                    f"[MISTRAL ERROR] "
                    f"HTTP {response.status_code}"
                )

                print(
                    response.text[:1000]
                )

                return random.choice(
                    self.error_messages
                )

            # -------------------------------------------
            # JSON RESPONSE
            # -------------------------------------------

            data = response.json()

            choices = data.get(
                "choices",
                []
            )

            if not choices:
                print(
                    "[MISTRAL ERROR] "
                    "No choices returned."
                )

                return random.choice(
                    self.error_messages
                )

            reply = (
                choices[0]
                .get("message", {})
                .get("content")
            )

            if not reply:
                return random.choice(
                    self.error_messages
                )

            return reply.strip()

        # -----------------------------------------------
        # TIMEOUT
        # -----------------------------------------------

        except requests.Timeout:

            print(
                "[MISTRAL ERROR] "
                "Request timeout."
            )

            return random.choice(
                self.error_messages
            )

        # -----------------------------------------------
        # REQUEST ERROR
        # -----------------------------------------------

        except requests.RequestException as e:

            print(
                f"[MISTRAL REQUEST ERROR] {e}"
            )

            return random.choice(
                self.error_messages
            )

        # -----------------------------------------------
        # OTHER ERROR
        # -----------------------------------------------

        except Exception as e:

            print(
                f"[CHATBOT ERROR] {e}"
            )

            return random.choice(
                self.error_messages
            )


# =======================================================
# API INSTANCE
# =======================================================

SonaliChat_api = ChatGptEs(
    api_key=MISTRAL_API_KEY
)


# =======================================================
# ©️ 2026-27 All Rights Reserved by Purvi Bots (TEAMPURVI)
# Developer : @TheSigmaCoder
# =======================================================

".env"

MISTRAL_API_KEY=YOUR_NEW_MISTRAL_API_KEY

Existing "chatbot.py"

Aapka existing code same rahega:

reply = SonaliChat_api.ask_question(message.text)

await message.reply_text(
    reply or "❖ ᴄʜᴀᴛʙᴏᴛ ᴇʀʀᴏʀ."
)

Required package:

pip install requests python-dotenv

⚠️ Jo Mistral API key aapne message mein paste ki thi, use rotate/revoke karke new key lagana zaroori hai.
