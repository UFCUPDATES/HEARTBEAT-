# =======================================================
# ©️ 2026-27 All Rights Reserved by Purvi Bots (TEAMPURVI) 🚀
# =======================================================

import asyncio
import random

from pyrogram import Client, filters
from pyrogram.types import (
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    Message,
)
from pyrogram.enums import ChatType

from config import (
    STICKER,
    FSUB,
    IMG,
    LOGGER_GROUP_ID,
    OWNER_ID,
    SUPPORT_GROUP,
    UPDATES_CHANNEL,
)

from SonaliChat import app
from SonaliChat.database import add_user, add_chat, get_fsub, chatsdb

# ==========================================
# 🔥 CRASH-PROOF COLOR BUTTON SETUP
# ==========================================
# हमने इसे खुद डिक्लेयर किया है ताकि ImportError कभी न आए!
class ButtonStyle:
    PRIMARY = 1   # Blue
    SUCCESS = 2   # Green
    DANGER = 3    # Red
    SECONDARY = 4 # Grey

def make_button(text, url=None, callback_data=None, style=ButtonStyle.PRIMARY):
    """
    स्मार्ट बटन मेकर: अगर Pyrofork सही से लोड हुआ तो कलर बटन बनाएगा,
    वरना बिना क्रैश हुए नॉर्मल बटन दे देगा।
    """
    try:
        if url:
            return InlineKeyboardButton(text=text, url=url, style=style)
        elif callback_data:
            return InlineKeyboardButton(text=text, callback_data=callback_data, style=style)
        else:
            return InlineKeyboardButton(text=text, style=style)
    except TypeError:
        # अगर Heroku ने पुराना Pyrogram लोड किया, तो यह फॉलबैक काम करेगा
        if url:
            return InlineKeyboardButton(text=text, url=url)
        elif callback_data:
            return InlineKeyboardButton(text=text, callback_data=callback_data)
        else:
            return InlineKeyboardButton(text=text)

# ==========================================

def get_stbutton(bot_username: str = ""):
    username = bot_username or (app.me.username if app.me else "bot")
    return [
        [
            make_button(
                text="✙ ʌᴅᴅ ϻє ʙᴧʙʏ ✙",
                url=(
                    f"https://t.me/{username}"
                    "?startgroup=s"
                    "&admin=delete_messages+manage_video_chats"
                    "+pin_messages+invite_users"
                ),
                style=ButtonStyle.SUCCESS,
            ),
        ],
        [
            make_button(
                text="⌯ ❍ᴡɴєʀ ⌯",
                url=f"tg://user?id={OWNER_ID}",
                style=ButtonStyle.PRIMARY,
            ),
            make_button(
                text="⌯ ᴧʙσᴜᴛ ⌯",
                callback_data="ABOUT",
                style=ButtonStyle.PRIMARY,
            ),
        ],
        [
            make_button(
                text="⌯ ʜєʟᴘ ᴧηᴅ ᴄσϻϻᴧηᴅs ⌯",
                callback_data="help",
                style=ButtonStyle.PRIMARY,
            ),
        ],
    ]


ABOUT_BUTTON = [
    [
        make_button(
            "⌯ 𝛅ᴜᴘᴘσʀᴛ ⌯",
            url=f"https://t.me/{SUPPORT_GROUP}",
            style=ButtonStyle.SUCCESS,
        ),
        make_button(
            "⌯ ᴜᴘᴅᴧᴛє ⌯",
            url=f"https://t.me/{UPDATES_CHANNEL}",
            style=ButtonStyle.PRIMARY,
        ),
    ],
    [
        make_button(
            "⌯ ʙᴧᴄᴋ ⌯",
            callback_data="HELP_BACK",
            style=ButtonStyle.DANGER,
        )
    ],
]


HELP_BACK = [
    [
        make_button(
            "𝛅ᴜᴘᴘᴏʀᴛ",
            url=f"https://t.me/{SUPPORT_GROUP}",
            style=ButtonStyle.SUCCESS,
        ),
        make_button(
            "вᴧᴄᴋ",
            callback_data="HELP_BACK",
            style=ButtonStyle.DANGER,
        ),
    ],
]


def get_start_text(bot_mention: str = "Bot"):
    return f"""
**╭────────────────────⦿
│❖ ʜєʏ ɪ'ϻ {bot_mention} 🥳
├────────────────────⦿
│✦ ɪ ᴧϻ ϻɪηɪ ᴄʜᴧᴛ ʙσᴛ. 🙌
│✦ ᴧɪ ʙᴧsєᴅ & sσϻє ғєᴧᴛᴜʀєs. 😆
├────────────────────⦿
│✦ ʀєᴘʟʏ ɪη ɢʀσᴜᴘs & ᴘʀɪᴠᴧᴛє.🥀
│✦ ηᴏ ᴧʙᴜsɪηɢ & zєʀσ ᴅσᴡηᴛɪϻє.🍫
│✦ ᴄʟɪᴄᴋ ʜєʟᴘ ʙᴜᴛᴛση ғσʀ ʜєʟᴘs.❤️‍🔥
├────────────────────⦿
│❖ ϻᴧᴅє ʙʏ...[˹𝐇єᴧʀ፝֠֩ᴛʙєᴧᴛ˼](t.me/{SUPPORT_GROUP})♡
╰────────────────────⦿**
"""


HELP_ABOUT = f"""
**─────────────────────────
❖ ᴧ ϻɪηɪ ᴄʜᴧᴛ ʙσᴛ ғσʀ ᴛєʟєɢʀᴧϻ ɢʀσᴜᴘs & ᴘʀɪᴠᴧᴛє
─────────────────────────
● ᴡʀɪᴛᴛєη ɪη ➥ [ᴩʏᴛʜση](https://www.python.org/)
● ᴅᴧᴛᴧʙᴧsє ➥ [ϻᴏηɢᴏ-ᴅʙ](https://www.mongodb.com/)
● ʀєsᴘσηᴄє [ᴄʜᴀᴛ-ɢᴘᴛ](https://openai.com/)
─────────────────────────
● ᴧη ᴧɪ ʙᴀsєᴅ ᴄʜᴀᴛ ʙσᴛ.
● ᴋєєᴘ ʏσᴜʀ ᴧᴄᴛɪᴠє ɢʀᴏᴜᴘ.
● ᴧᴅᴅ ϻє ηᴏᴡ ʙᴧʙʏ ɪɴ ʏᴏᴜʀ ɢʀᴏᴜᴘs.
─────────────────────────
❖ υᴘᴅᴧᴛєs ᴄʜᴧηηєʟ ➥ [ᴛᴀᴍᴀɴɴᴀ-ʙᴏᴛs](https://t.me/{UPDATES_CHANNEL})
❖ sυᴘᴘσʀᴛ ᴄʜᴧᴛ ➥ [ᴜᴘᴅᴀᴛᴇs](https://t.me/{SUPPORT_GROUP})
❖ ʙᴏᴛ σᴡηєʀ ➥ [𝐇єᴧʀ፝֠֩ᴛʙєᴧᴛ](https://t.me/l_HEART_BEAT_l)
❖ ʀєᴘσ ʟɪηᴋ ➥ [ᴄʟɪᴄᴋ-ʜєʀє](https://t.me/TamannaCloneBot)
─────────────────────────**
"""


HELP_READ = f"""
**<u>⊚ ᴀᴠᴀɪʟᴀʙʟᴇ ᴄᴏᴍᴍᴀɴᴅs  :</u>

<u>⊚ ᴀʟʟ ᴜsᴇʀs :</u>

/start - sᴛᴀʀᴛ ᴛʜᴇ ʙᴏᴛ.
/ping - ᴄʜᴇᴀᴋ ʙᴏᴛ ᴀʟɪᴠᴇ ᴏʀ ᴅᴇᴀᴅ.
/help - sᴇᴇ ʜᴇʟᴘ ᴘᴀɴɴᴇʟ.
/stats - ᴄʜᴇᴀᴋ ʙᴏᴛ sᴛᴀᴛs.
/id - ɢᴇᴛ ʏᴏᴜʀ ᴜsᴇʀ ɪᴅ 

<u>⊚ ɢʀᴏᴜᴘ ᴀᴅᴍɪɴ :</u>

/chabot - ᴇɴᴀʙʟᴇ / ᴅɪsᴀʙʟᴇ ʜᴀɴᴅʟɪɴɢ

➻ ɴᴏᴛᴇ : ᴏɴʟʏ ᴡᴏʀᴋs ɪɴ ɢʀᴏᴜᴘs

<u>⊚ ᴏɴʟʏ ᴏᴡɴᴇʀ :</u>

/broadcast message - sᴇɴᴅ ᴍᴇssᴀɢᴇ ᴛᴏ ᴀʟʟ ɢʀᴏᴜᴘs & ᴜsᴇʀs.

✦ 𝐏ᴏᴡᴇʀᴇᴅ вʏ » [𝐇єᴧʀ፝֠֩ᴛʙєᴧᴛ](t.me/l_HEART_BEAT_l)**
"""


async def edit_panel(message: Message, text: str, markup: InlineKeyboardMarkup):
    """Safely edits caption if message has photo, else edits text."""
    try:
        if message.photo:
            await message.edit_caption(caption=text, reply_markup=markup)
        else:
            await message.edit_text(text=text, reply_markup=markup)
    except Exception:
        pass


@app.on_message(filters.command(["start"]) & ~filters.bot)
async def start(client: Client, m: Message):
    if FSUB and not await get_fsub(client, m):
        return

    if m.chat.type == ChatType.PRIVATE:
        user_id = m.from_user.id
        await add_user(user_id, m.from_user.username or None)

        if STICKER and isinstance(STICKER, list):
            try:
                umm = await m.reply_sticker(sticker=random.choice(STICKER))
                await asyncio.sleep(1)
                await umm.delete()
            except Exception:
                pass

        log_msg = (
            "**✦ ηєᴡ ᴜsєʀ sᴛᴧʀᴛєᴅ ᴛʜє ʙσᴛ**\n\n"
            f"**➻ ᴜsєʀ :** [{m.from_user.first_name}](tg://user?id={user_id})\n"
            f"**➻ ɪᴅ :** `{user_id}`"
        )

        try:
            await client.send_message(LOGGER_GROUP_ID, log_msg)
        except Exception:
            pass

        purvi = await m.reply_text("**ꜱᴛᴧʀᴛɪηɢ....🥀**")
        await asyncio.sleep(0.7)
        await purvi.edit("**ᴘɪηɢ ᴘσηɢ...🍫**")
        await asyncio.sleep(0.5)
        await purvi.edit("**ꜱᴛᴧʀᴛєᴅ.....😱**")
        await asyncio.sleep(0.5)

        try:
            await purvi.delete()
        except Exception:
            pass

        bot_user = client.me or await client.get_me()
        await m.reply_photo(
            photo=random.choice(IMG),
            caption=get_start_text(bot_user.mention),
            reply_markup=InlineKeyboardMarkup(get_stbutton(bot_user.username)),
        )


@app.on_message(filters.new_chat_members)
async def on_new_chat_members(client: Client, message: Message):
    me = client.me or await client.get_me()
    if me.id not in [user.id for user in message.new_chat_members]:
        return

    chat_id = message.chat.id
    chat_title = message.chat.title
    added_by = message.from_user.mention if message.from_user else "Unknown User"
    chatusername = f"@{message.chat.username}" if message.chat.username else "Private Chat"

    try:
        chat_info = await client.get_chat(chat_id)
        total_members = chat_info.members_count
    except Exception:
        total_members = "Unknown"

    try:
        invite_link = await client.export_chat_invite_link(chat_id)
    except Exception:
        invite_link = f"https://t.me/{SUPPORT_GROUP}"

    await add_chat(chat_id, chat_title)

    await message.reply_photo(
        photo=random.choice(IMG),
        caption=get_start_text(me.mention),
        reply_markup=InlineKeyboardMarkup(
            [
                [
                    make_button(
                        "ᴧᴅᴅ ϻє ʙᴧʙʏ",
                        url=(
                            f"https://t.me/{me.username}"
                            "?startgroup=s"
                            "&admin=delete_messages+manage_video_chats"
                            "+pin_messages+invite_users"
                        ),
                        style=ButtonStyle.SUCCESS,
                    ),
                    make_button(
                        "sᴜᴘᴘσʀᴛ",
                        url=f"https://t.me/{SUPPORT_GROUP}",
                        style=ButtonStyle.PRIMARY,
                    ),
                ]
            ]
        ),
    )

    log_msg = (
        "<b>✦ ʙᴏᴛ #ᴀᴅᴅᴇᴅ ɪɴ ᴀ ɢʀᴏᴜᴘ</b>\n\n"
        f"**⚘ ɢʀᴏᴜᴘ ɴᴀᴍᴇ :** {chat_title}\n"
        f"**⚘ ɢʀᴏᴜᴘ ɪᴅ :** {chat_id}\n"
        f"**⚘ ᴜsᴇʀɴᴀᴍᴇ :** {chatusername}\n"
        f"**⚘ ᴛᴏᴛᴀʟ ᴍᴇᴍʙᴇʀs :** {total_members}\n"
        f"**⚘ ɢʀᴏᴜᴘ ʟɪɴᴋ : [ᴛᴀᴘ ʜᴇʀᴇ]({invite_link})**\n"
        f"**⚘ ᴀᴅᴅᴇᴅ ʙʏ :** {added_by}"
    )

    try:
        await client.send_photo(
            LOGGER_GROUP_ID,
            photo=random.choice(IMG),
            caption=log_msg,
            reply_markup=InlineKeyboardMarkup(
                [[make_button("ɢʀᴏᴜᴘ ʟɪɴᴋ", url=invite_link, style=ButtonStyle.PRIMARY)]]
            ),
        )
    except Exception:
        pass


@app.on_message(filters.left_chat_member)
async def on_left_chat_member(client: Client, message: Message):
    me = client.me or await client.get_me()
    if not message.left_chat_member or me.id != message.left_chat_member.id:
        return

    chat_id = message.chat.id
    chat_title = message.chat.title
    remove_by = message.from_user.mention if message.from_user else "Unknown User"

    await chatsdb.delete_one({"chat_id": chat_id})

    left_msg = (
        "<b>✦ ʙᴏᴛ #ʟᴇғᴛ ᴀ ɢʀᴏᴜᴘ</b>\n\n"
        f"**⚘ ɢʀᴏᴜᴘ ɴᴀᴍᴇ :** {chat_title}\n"
        f"**⚘ ɢʀᴏᴜᴘ ɪᴅ :** {chat_id}\n"
        f"**⚘ ʀᴇᴍᴏᴠᴇᴅ ʙʏ :** {remove_by}"
    )

    group_url = f"https://t.me/{message.chat.username}" if message.chat.username else f"https://t.me/{SUPPORT_GROUP}"

    try:
        await client.send_photo(
            LOGGER_GROUP_ID,
            photo=random.choice(IMG),
            caption=left_msg,
            reply_markup=InlineKeyboardMarkup(
                [[make_button("sᴇᴇ ɢʀᴏᴜᴘ", url=group_url, style=ButtonStyle.PRIMARY)]]
            ),
        )
    except Exception:
        pass


@app.on_message(filters.command("help"))
async def help_command(client: Client, message: Message):
    me = client.me or await client.get_me()
    await message.reply_photo(
        photo=random.choice(IMG),
        caption=HELP_READ,
        reply_markup=InlineKeyboardMarkup(
            [
                [
                    make_button(
                        "➕ ᴀᴅᴅ ᴍᴇ",
                        url=(
                            f"https://t.me/{me.username}"
                            "?startgroup=s"
                            "&admin=delete_messages+manage_video_chats"
                            "+pin_messages+invite_users"
                        ),
                        style=ButtonStyle.SUCCESS,
                    ),
                    make_button(
                        "💬 sᴜᴘᴘᴏʀᴛ",
                        url=f"https://t.me/{SUPPORT_GROUP}",
                        style=ButtonStyle.PRIMARY,
                    ),
                ]
            ]
        ),
    )


@app.on_callback_query(filters.regex("^help$"))
async def help_button(client: Client, callback_query: CallbackQuery):
    keyboard = InlineKeyboardMarkup(
        [
            [
                make_button("🔙 ʙᴀᴄᴋ", callback_data="back", style=ButtonStyle.DANGER),
                make_button("💬 sᴜᴘᴘᴏʀᴛ", url=f"https://t.me/{SUPPORT_GROUP}", style=ButtonStyle.SUCCESS),
            ]
        ]
    )
    await callback_query.answer()
    await edit_panel(callback_query.message, HELP_READ, keyboard)


@app.on_callback_query(filters.regex("^back$"))
async def back_to_menu(client: Client, callback_query: CallbackQuery):
    me = client.me or await client.get_me()
    await callback_query.answer()
    await edit_panel(
        callback_query.message,
        get_start_text(me.mention),
        InlineKeyboardMarkup(get_stbutton(me.username)),
    )


@app.on_callback_query(filters.regex("^ABOUT$"))
async def about_section(client: Client, callback_query: CallbackQuery):
    await callback_query.answer()
    await edit_panel(
        callback_query.message,
        HELP_ABOUT,
        InlineKeyboardMarkup(ABOUT_BUTTON),
    )


@app.on_callback_query(filters.regex("^HELP_BACK$"))
async def help_back(client: Client, callback_query: CallbackQuery):
    me = client.me or await client.get_me()
    await callback_query.answer()
    await edit_panel(
        callback_query.message,
        get_start_text(me.mention),
        InlineKeyboardMarkup(get_stbutton(me.username)),
    )


@app.on_callback_query(filters.regex("^close$"))
async def close_callback(client: Client, callback_query: CallbackQuery):
    await callback_query.answer()
    try:
        await callback_query.message.delete()
    except Exception:
        pass
