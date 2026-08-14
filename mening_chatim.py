from aiogram import Router
from aiogram.types import ChatMemberUpdated
from database import Group

router = Router()


@router.my_chat_member()
async def all_my_chat(event: ChatMemberUpdated):
    """Bot guruhga qo'shilganda / adminlikka o'zgarganda ishlaydi"""
    old_status = event.old_chat_member.status
    new_status = event.new_chat_member.status
    chat_id = event.chat.id
    chat_title = event.chat.title or "Nomsiz guruh"


    await Group.create_not_exists(title=chat_title, chatID=chat_id)

    if new_status == "administrator":
        await Group.update_admin(chatID=chat_id, admin=True)
        await event.bot.send_message(
            chat_id=chat_id,
            text="👑 Bot guruhda admin etib belgilandi!"
        )

    elif new_status == "member" and old_status == "administrator":
        await Group.update_admin(chatID=chat_id, admin=False)
        await event.bot.send_message(
            chat_id=chat_id,
            text="⚠️ Bot guruhda adminlikdan olindi!"
        )

    elif new_status == "member" and old_status in ["left", "kicked"]:
        await Group.update_admin(chatID=chat_id, admin=False)
        await event.bot.send_message(
            chat_id=chat_id,
            text="👋 Assalomu alaykum! Bot guruhga qo'shildi!"
        )

    elif new_status in ["left", "kicked"]:
        await Group.update_admin(chatID=chat_id, admin=False)
        print(f"Bot guruhdan chiqarildi: {chat_title} ({chat_id})")