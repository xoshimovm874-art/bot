
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Salom! Menga xabar yozing.")


@dp.message()
async def echo(message: Message):
    if message.text:
        await message.answer(message.text)


async def main():
    bot = Bot(token="9200464275:AAHLgYJJMnvaMbhZd8kD4I9t9x0iwDQ-ME4")
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
