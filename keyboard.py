from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def settings_keyboard(guruh):
    """
    guruh - bu database dan kelgan tuple:
    [0]=id, [1]=chatID, [2]=title,
    [3]=is_welcome, [4]=is_join_delete,
    [5]=is_link_delete, [6]=is_bad_word_delete,
    [7]=is_admin, [8]=created_at
    """
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Salomlashuv xabari: " + ("✅ Yoqilgan" if guruh[3] else "❌ O'chirilgan"),
                    callback_data="settings_is_welcome",
                    style="success"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Kirdi/chiqdi xabarlari: " + ("✅ Yoqilgan" if guruh[4] else "❌ O'chirilgan"),
                    callback_data="settings_is_join_delete",
                    style="primary"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Reklama bloklash: " + ("✅ Yoqilgan" if guruh[5] else "❌ O'chirilgan"),
                    callback_data="settings_is_link_delete",
                    style="primary"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Odobsiz so'zlar cheklovi: " + ("✅ Yoqilgan" if guruh[6] else "❌ O'chirilgan"),
                    callback_data="settings_is_bad_word_delete",
                    style="danger"
                )
            ],
        ]
    )