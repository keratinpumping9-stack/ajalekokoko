from fastapi import FastAPI
from app.bot import bot, dp
from app.api.routes import router
from app.core.config import settings
import logging
import asyncio

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Translategram Bot")

app.include_router(router)

@app.get("/")
async def root():
    return {"status": "ok", "message": "Translategram Bot is running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.on_event("startup")
async def on_startup():
    logger.info("Starting bot...")
    # Set webhook if URL is provided
    if settings.WEBHOOK_URL:
        from app.core.webhook import set_webhook
        await set_webhook()

@app.on_event("shutdown")
async def on_shutdown():
    logger.info("Shutting down bot...")
    await bot.session.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=settings.PORT)
