from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config import VOICES, STYLES

def voice_menu():
    kb = InlineKeyboardBuilder()
    for voice in VOICES.keys():
        kb.add(InlineKeyboardButton(text=voice, callback_data=f"voice_{voice}"))
    kb.add(InlineKeyboardButton(text="Добавить новый голос", callback_data="add_new_voice"))
    return kb.as_markup()

def style_menu():
    kb = InlineKeyboardBuilder()
    for style in STYLES:
        kb.add(InlineKeyboardButton(text=style, callback_data=f"style_{style}"))
    kb.add(InlineKeyboardButton(text="Назад", callback_data="back_menu"))
    return kb.as_markup()

def tts_shortcuts():
    kb = InlineKeyboardBuilder()
    kb.add(InlineKeyboardButton(text="Повторить", callback_data="repeat_tts"))
    kb.add(InlineKeyboardButton(text="Изменить стиль", callback_data="change_style"))
    kb.add(InlineKeyboardButton(text="В меню", callback_data="back_menu"))
    return kb.as_markup()
