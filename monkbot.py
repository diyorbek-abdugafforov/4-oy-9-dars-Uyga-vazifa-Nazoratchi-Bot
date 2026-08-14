import asyncio
from aiogram import Bot, Dispatcher, F, Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.exceptions import TelegramBadRequest

from database import User, Group
from guruh import has_link_text, router as guruh_router
from mening_chatim import router as mening_chatim_router
from bad_words import has_bad_word


TOKEN = "bu joyga token qo'yasiz"

bot = Bot(token=TOKEN)
dp = Dispatcher()

dp.include_router(mening_chatim_router)

dp.include_router(guruh_router)


main_router = Router()


@main_router.edited_message(F.chat.type.in_({"group", "supergroup"}))
async def edit_message(message: Message):
    """Tahrirlangan xabarlarda havola bo'lsa o'chiradi"""
    guruh = await Group.get(chatID=message.chat.id)
    if not guruh or not guruh[5]:
        return

    has_entities_link = False
    if message.entities:
        for entit in message.entities:
            if entit.type in ["url", "mention", "text_link"]:
                has_entities_link = True
                break

    if has_entities_link or has_link_text(message.html_text or ""):
        try:
            await message.delete()
    
            if message.from_user:
                user_mention = f"<a href='tg://user?id={message.from_user.id}'>{message.from_user.full_name}</a>"
            else:
                user_mention = "Foydalanuvchi"

            warn = await message.answer(
                f"⚠️ {user_mention}, iltimos reklama tarqatmang!\n"
                f"Xabaringiz o'chirildi.",
                parse_mode="HTML"
            )
            
            await asyncio.sleep(5)
            await warn.delete()
        except TelegramBadRequest:
            pass


@main_router.message()
async def all_messages(message: Message):
    """Barcha xabarlarni qayta ishlaydi"""

   
    if message.from_user:
        await User.create_not_exists(
            full_name=message.from_user.full_name,
            chatID=message.from_user.id,
            username=message.from_user.username
        )

   
    if message.chat.type == "private":
        if message.text and message.text.startswith("/start"):
            await message.answer("👋 Assalomu alaykum! Men Guruh Boshqaruv Botiman.")
        return

   
    guruh = await Group.get(chatID=message.chat.id)
    if not guruh:
        guruh = await Group.create_not_exists(
            title=message.chat.title,
            chatID=message.chat.id
        )
        if not guruh:
            return

   
    if message.new_chat_members or message.left_chat_member:
        if guruh[3] and message.new_chat_members:
            for new_member in message.new_chat_members:
                await message.answer(f"👋 {new_member.full_name}, guruhga xush kelibsiz!")

        if guruh[4]:
            try:
                await message.delete()
            except TelegramBadRequest:
                pass
        return

   
    if message.poll:
        try:
            await message.delete()
        except TelegramBadRequest:
            pass
        return


    if guruh[5]:
        has_link = False
        if message.entities:
            for entit in message.entities:
                if entit.type in ["url", "mention", "text_link"]:
                    has_link = True
                    break

        if has_link or has_link_text(message.html_text or ""):
            try:
                await message.delete()
                if message.from_user:
                    user_mention = f"<a href='tg://user?id={message.from_user.id}'>{message.from_user.full_name}</a>"
                else:
                    user_mention = "Foydalanuvchi"

                warn = await message.answer(
                    f"⚠️ {user_mention}, iltimos reklama tarqatmang!\n"
                    f"Xabaringiz o'chirildi.",
                    parse_mode="HTML"
                )
                await asyncio.sleep(5)
                await warn.delete()
            except TelegramBadRequest:
                pass
            return

    if guruh[6]:
        found_word = has_bad_word(message.text or message.caption or "")
        if found_word:
            try:
                await message.delete()

                if message.from_user:
                    user_mention = f"<a href='tg://user?id={message.from_user.id}'>{message.from_user.full_name}</a>"
                else:
                    user_mention = "Foydalanuvchi"

                warn = await message.answer(
                    f"🤬 {user_mention}, iltimos odobli so'zlang!\n"
                    f"Xabaringiz o'chirildi.",
                    parse_mode="HTML"
                )
                await asyncio.sleep(5)
                await warn.delete()
            except TelegramBadRequest:
                pass
            return



dp.include_router(main_router)


async def main():
    await User.create_table()
    await Group.create_table()
    print("✅ Bot muvaffaqiyatli ishga tushdi!\n")

    await dp.start_polling(
        bot,
        allowed_updates=[
            "message",
            "edited_message",
            "chat_member",
            "my_chat_member",
            "callback_query"
        ]
    )


if __name__ == "__main__":
    asyncio.run(main())
