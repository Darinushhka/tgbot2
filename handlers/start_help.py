from aiogram import types
from aiogram.filters import Command
from keyboards import voice_menu
from states import TTSStates
from aiogram.fsm.context import FSMContext

async def register_start_help(dp):
    @dp.message(Command("start"))
    async def cmd_start(message: types.Message, state: FSMContext):
        await state.clear()
        sent = await message.answer("Выберите голос:", reply_markup=voice_menu())
        await state.update_data(last_msg_id=sent.message_id)

    @dp.message(Command("help"))
    async def cmd_help(message: types.Message):
        await message.answer(
            "1️⃣ Выберите голос в меню.\n"
            "2️⃣ Введите текст на русском.\n"
            "3️⃣ Выберите стиль озвучки.\n"
            "Бот переведет текст на испанский и отправит голосовое сообщение."
        )
