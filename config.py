TELEGRAM_BOT_TOKEN = "токен"
ELEVENLABS_API_KEY = "11лабс"
DEEPL_API_KEY = "перекладач"
DEEPL_API_URL = "https://api-free.deepl.com/v2/translate"

VOICES = {
    "Сантьяго": "айді встав",
    "Диего": "айді встав",
    "Себастьян": "айді встав"
}

STYLES = ["Агрессивный", "Дружелюбный", "Эмоциональный", "Сопереживающий"]

STYLE_PARAMS = {
    "Агрессивный": {"stability": 0.1, "similarity_boost": 0.5, "pitch": -0.3, "speed": 1.2, "emphasis": 0.9},
    "Дружелюбный": {"stability": 0.9, "similarity_boost": 0.95, "pitch": 0.3, "speed": 0.95, "emphasis": 0.3},
    "Эмоциональный": {"stability": 0.35, "similarity_boost": 0.9, "pitch": 0.1, "speed": 1.0, "emphasis": 0.7},
    "Сопереживающий": {"stability": 0.5, "similarity_boost": 0.75, "pitch": 0.0, "speed": 0.9, "emphasis": 0.6},
}
