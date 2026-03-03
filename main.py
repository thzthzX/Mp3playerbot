import asyncio
import aiogram
from routers.start import start_router
from routers.searcher import search_router
from routers.skysound import skysound_router

# Твій токен
bot = aiogram.Bot(token='8484010700:AAH5WIWuwIZaYpEqkR5sBohctkdds6hT4AE')
dp = aiogram.Dispatcher()

async def run_bot():
    # Підключаємо всі роутери
    dp.include_router(start_router)
    dp.include_router(search_router)
    dp.include_router(skysound_router)

    print("Бот запущений...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(run_bot())