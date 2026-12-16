import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN не найден")

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привет, брат! 🔥\n\n"
        "Я бот для поиска видеокарт на Авито!\n"
        "🎮 AMD RX 580\n"
        "💰 До 5000 рублей\n"
        "📍 Вся Россия\n"
        "⏱ Скоро подключим поиск объявлений!"
    )


async def main():
    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
