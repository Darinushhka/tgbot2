from aiogram import types
from aiogram.fsm.context import FSMContext
from states import TTSStates
from keyboards import voice_menu, style_menu, tts_shortcuts
from style_selection import generate_tts

async def register_shortcuts(dp):
    @dp.callback_query(lambda c: c.data in ["repeat_tts", "change_style", "back_menu"])
    async def tts_shortcuts_handler(callback: types.CallbackQuery, state: FSMContext):
        if callback.data == "repeat_tts":
            data = await state.get_data()
            await generate_tts(callback, state, data.get("selected_style", "Дружелюбный"))
        elif callback.data == "change_style":
            await state.set_state(TTSStates.await_style)
            await callback.message.answer("Выберите стиль озвучки:", reply_markup=style_menu())
        elif callback.data == "back_menu":
            await state.clear()
            await callback.message.answer("Выберите голос:", reply_markup=voice_menu())
