from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from app.core.config import settings

bot = Bot(
    token=settings.BOT_TOKEN,
    default=DefaultBotProperties(parse_mode="HTML")
)
dp = Dispatcher()

# Import and register handlers
from app.handlers import start, translate, pair_select, admin

def register_handlers():
    dp.include_router(start.router)
    dp.include_router(translate.router)
    dp.include_router(pair_select.router)
    dp.include_router(admin.router)

register_handlers()
