import os
import aiohttp
from config import DEEPL_API_KEY, DEEPL_API_URL, ELEVENLABS_API_KEY, STYLE_PARAMS, VOICES
from aiogram.types import FSInputFile

async def translate_ru_to_es(text: str) -> str:
    async with aiohttp.ClientSession() as session:
        payload = {"auth_key": DEEPL_API_KEY, "text": text, "source_lang": "RU", "target_lang": "ES"}
        async with session.post(DEEPL_API_URL, data=payload) as resp:
            result = await resp.json()
            return result['translations'][0]['text']

async def generate_tts_file(user_id: int, voice_name: str, text: str, style: str) -> FSInputFile:
    voice_id = VOICES[voice_name]
    tts_url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    headers = {"xi-api-key": ELEVENLABS_API_KEY, "Content-Type": "application/json"}
    payload = {"text": text, "voice_settings": STYLE_PARAMS.get(style, {"stability": 0.75, "similarity_boost": 0.75})}

    audio_path = f"tts_{user_id}.ogg"
    async with aiohttp.ClientSession() as session:
        async with session.post(tts_url, headers=headers, json=payload) as resp:
            audio_bytes = await resp.read()
            with open(audio_path, "wb") as f:
                f.write(audio_bytes)

    return FSInputFile(audio_path)
