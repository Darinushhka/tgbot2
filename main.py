import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import TELEGRAM_BOT_TOKEN
from handlers.start_help import register_start_help
from handlers.voice_selection import register_voice_selection
from handlers.style_selection import register_style_selection
from handlers.shortcuts import register_shortcuts
from handlers.add_voice import register_add_voice

bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

async def main():
    await register_start_help(dp)
    await register_voice_selection(dp)
    await register_style_selection(dp)
    await register_shortcuts(dp)
    await register_add_voice(dp)

    print("Бот запущений...")
    await dp.start_polling(bot)

asyncio.run(main())
