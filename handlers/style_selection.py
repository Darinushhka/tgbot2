from aiogram import types
from aiogram.fsm.context import FSMContext
from states import TTSStates
from keyboards import style_menu, tts_shortcuts
from utils import translate_ru_to_es, generate_tts_file
import os

async def register_style_selection(dp):
    @dp.message(TTSStates.await_text)
    async def get_text(message: types.Message, state: FSMContext):
        if len(message.text) > 1000:
            await message.answer("Текст слишком длинный. Отправьте до 1000 символов.")
            return
        await state.update_data(source_text_ru=message.text)
        await state.set_state(TTSStates.await_style)

        sent = await message.answer("Выберите стиль озвучки:", reply_markup=style_menu())
        await state.update_data(last_msg_id=sent.message_id)

    @dp.callback_query(lambda c: c.data.startswith("style_"))
    async def choose_style(callback: types.CallbackQuery, state: FSMContext):
        style = callback.data.split("_", 1)[1]
        await state.update_data(selected_style=style)
        await generate_tts(callback, state, style)

async def generate_tts(callback: types.CallbackQuery, state: FSMContext, style: str):
    data = await state.get_data()
    text_ru = data['source_text_ru']
    voice_name = data['selected_voice']

    await state.set_state(TTSStates.processing_tts)
    try:
        await callback.message.edit_text("Генерирую голос... ⏳")
    except:
        await callback.message.answer("Генерирую голос... ⏳")

    text_es = await translate_ru_to_es(text_ru)

    voice_file = await generate_tts_file(callback.from_user.id, voice_name, text_es, style)

    sent = await callback.message.answer_voice(
        voice_file,
        caption=f"Готово ✅\nГолос: {voice_name}, Стиль: {style}\nТекст (ES): \"{text_es}\"",
        reply_markup=tts_shortcuts()
    )

    os.remove(voice_file.path)
    await state.set_state(TTSStates.done)
    await state.update_data(last_msg_id=sent.message_id)
