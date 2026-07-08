import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    if not BOT_TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN environment variable is required")

    WEBHOOK_URL: str = os.getenv("WEBHOOK_URL", "")
    WEBHOOK_PATH: str = "/webhook"
    PORT: int = int(os.getenv("PORT", 8000))

    # Translation settings
    DEFAULT_TARGET_LANG: str = "en"
    MAX_TEXT_LENGTH: int = 4096
    DEFAULT_INTERMEDIATE_LANGUAGE: str = "en"

    # Model settings [citation:2]
    USE_LIGHTWEIGHT_MODEL: bool = True  # Use Helsinki-NLP/opus-mt models

settings = Settings()
