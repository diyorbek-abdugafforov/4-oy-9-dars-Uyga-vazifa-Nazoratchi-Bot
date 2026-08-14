import re
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from database import Group
from keyboard import settings_keyboard


LINK_PATTERN = re.compile(
    r"""
    (
        https?://[^\s]+ |                
        www\.[^\s]+ |                     
        t\.me/[a-zA-Z0-9_]+ |             
        telegram\.me/[a-zA-Z0-9_]+ |       
        @[a-zA-Z0-9_]{5,32} |              
        <a\s+href=["'][^"']+["'].*?>.*?</a>  
    )
    """,
    re.IGNORECASE | re.VERBOSE
)


def has_link_text(text: str) -> bool:
    """Matnda havola bor-yo'qligini tekshiradi"""
    if not text:
        return False
    return bool(LINK_PATTERN.search(text))



router = Router()


@router.message(Command("settings"), F.chat.type.in_({"group", "supergroup"}))
async def settings_group(message: Message):
    """Guruh sozlamalarini ko'rsatadi (faqat admin uchun)"""

   
    is_anon_admin = (
        message.sender_chat is not None and
        message.sender_chat.id == message.chat.id
    )

    if not is_anon_admin:

        chat_member = await message.bot.get_chat_member(
            chat_id=message.chat.id,
            user_id=message.from_user.id
        )
        print(f"👤 Foydalanuvchi: {message.from_user.full_name}")
        print(f"🔑 Status: {chat_member.status}")

        if chat_member.status not in ["administrator", "creator"]:
            await message.reply("❌ Siz guruhda admin emassiz!")
            return
    else:
        print("👑 Anonim admin /settings ishlatdi")

    guruh = await Group.create_not_exists(
        title=message.chat.title,
        chatID=message.chat.id
    )

    await message.reply(
        text="⚙️ <b>Guruh sozlamalari:</b>",
        reply_markup=settings_keyboard(guruh),
        parse_mode="HTML"
    )


@router.callback_query(F.data.startswith("settings_"))
async def update_group_settings(callback: CallbackQuery):
    """Guruh sozlamasini yangilaydi (faqat admin uchun)"""

 
    is_anon_admin = (
        callback.message.sender_chat is not None and
        callback.message.sender_chat.id == callback.message.chat.id
    )

    if not is_anon_admin:
        chat_member = await callback.bot.get_chat_member(
            chat_id=callback.message.chat.id,
            user_id=callback.from_user.id
        )
        if chat_member.status not in ["administrator", "creator"]:
            await callback.answer("❌ Faqat guruh adminlari o'zgartira oladi!", show_alert=True)
            return


    field_name = callback.data.replace("settings_", "")

    guruh = await Group.get(chatID=callback.message.chat.id)
    if not guruh:
        await callback.answer("Guruh topilmadi!", show_alert=True)
        return


    current_value = guruh[Group.columns.index(field_name)]
    new_value = not current_value

    await Group.update(
        chatID=guruh[1],
        column=field_name,
        value=new_value
    )


    updated_guruh = await Group.get(chatID=callback.message.chat.id)

    await callback.answer("✅ Sozlama o'zgartirildi!")
    await callback.message.edit_text(
        text="⚙️ <b>Guruh sozlamalari:</b>",
        reply_markup=settings_keyboard(updated_guruh),
        parse_mode="HTML"
    )