import os
import aiohttp
from aiogram import types
from aiogram.fsm.context import FSMContext
from states import TTSStates
from keyboards import voice_menu
from moviepy.editor import VideoFileClip
from config import ELEVENLABS_API_KEY, VOICES

async def register_add_voice(dp):
    @dp.callback_query(lambda c: c.data == "add_new_voice")
    async def add_new_voice(callback: types.CallbackQuery, state: FSMContext):
        await state.set_state(TTSStates.await_voice_media)
        await callback.message.answer("Отправьте аудио или видео файл для создания нового голоса.")

    @dp.message(TTSStates.await_voice_media)
    async def receive_voice_media(message: types.Message, state: FSMContext):
        if message.content_type not in ["voice", "audio", "video"]:
            await message.answer("Отправьте аудио или видео файл.")
            return

        
        file_id = message.video.file_id if message.content_type == "video" else \
                  message.audio.file_id if message.content_type == "audio" else message.voice.file_id
        file = await message.bot.get_file(file_id)
        file_bytes = await message.bot.download_file(file.file_path)

        
        if message.content_type == "video":
            temp_video = f"temp_{message.from_user.id}.mp4"
            with open(temp_video, "wb") as f:
                f.write(file_bytes.read())
            clip = VideoFileClip(temp_video)
            audio_path = f"custom_{message.from_user.id}.wav"
            clip.audio.write_audiofile(audio_path, fps=44100)
            clip.close()
            os.remove(temp_video)
        else:
            audio_path = f"custom_{message.from_user.id}.mp3"
            with open(audio_path, "wb") as f:
                f.write(file_bytes.read())

        
        async with aiohttp.ClientSession() as session:
            headers = {"xi-api-key": ELEVENLABS_API_KEY}
            form = aiohttp.FormData()
            form.add_field("name", f"Custom_{message.from_user.id}")
            form.add_field("files", open(audio_path, "rb"), filename=os.path.basename(audio_path), content_type="audio/mpeg")
            async with session.post("https://api.elevenlabs.io/v1/voices/add", headers=headers, data=form) as resp:
                result = await resp.json()
                custom_voice_id = result.get("voice_id")
                if custom_voice_id:
                    VOICES[f"Custom_{message.from_user.id}"] = custom_voice_id
                    await message.answer("Новый голос добавлен ✅", reply_markup=voice_menu())
                else:
                    await message.answer(f"Ошибка при создании голоса: {await resp.text()}")

        os.remove(audio_path)
        await state.set_state(TTSStates.done)
