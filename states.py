from aiogram.fsm.state import StatesGroup, State

class TTSStates(StatesGroup):
    select_voice = State()
    await_text = State()
    await_style = State()
    processing_tts = State()
    done = State()
    await_voice_media = State()
