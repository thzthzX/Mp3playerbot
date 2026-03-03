from aiogram import Bot, Dispatcher
from routers import root_router as main_router
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
import asyncio


async def main():
    bot = Bot(token="8484010700:AAH5WIWuwIZaYpEqkR5sBohctkdds6hT4AE")
    dp = Dispatcher()
    

    dp.include_router(main_router)
    
    await dp.start_polling(bot)



if __name__ == "__main__":
    asyncio.run(main())