import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "❤️ LOVE CHAT ga xush kelibsiz!\n\n"
        "👤 Tanishuv uchun /profile bosing.\n"
        "🔎 Odamlarni izlash: /search\n"
        "⭐ Har bir SMS: 1 Stars"
    )

@dp.message(lambda m: m.text == "/profile")
async def profile(message: Message):
    await message.answer("👤 Profil yaratish tez orada!")

@dp.message(lambda m: m.text == "/search")
async def search(message: Message):
    await message.answer("❤️ Tanishuv izlash tez orada!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())