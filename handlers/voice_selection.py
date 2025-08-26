from aiogram import types
from aiogram.fsm.context import FSMContext
from states import TTSStates
from keyboards import style_menu

async def register_voice_selection(dp):
    @dp.callback_query(lambda c: c.data.startswith("voice_"))
    async def choose_voice(callback: types.CallbackQuery, state: FSMContext):
        voice_name = callback.data.split("_", 1)[1]
        await state.update_data(selected_voice=voice_name)
        await state.set_state(TTSStates.await_text)

        await callback.message.edit_text(
            "Введите текст для озвучки на русском:\n"
            "Я автоматически переведу на испанский и озвучу выбранным голосом."
        )
