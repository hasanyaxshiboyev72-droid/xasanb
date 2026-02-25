import asyncio
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import Command
from googletrans import Translator

from buttons import menu

load_dotenv()
TOKEN = getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()
translator = Translator()


@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(f"Salom {message.from_user.full_name}Tarjima botiga xush kelibsiz!", reply_markup=menu)


@dp.message(F.text == "📚 Tarjima")
async def tarjima_handler(message: Message):
    await message.answer("Ruscha yoki Inglizcha matn yuboring:")


@dp.message(F.text == "ℹ️ Bot haqida")
async def about_handler(message: Message):
    await message.answer("Bu bot rus tilidan va ingliz tilidan o‘zbek tiliga tarjima qiladi.")


@dp.message(F.text == "📖 Qo'llanma")
async def help_handler(message: Message):
    await message.answer("1️⃣ Tarjima tugmasini bosing\n2️⃣ Matn yuboring")


@dp.message(F.text == "🌐 Til haqida")
async def til_handler(message: Message):
    await message.answer("Qo'llab-quvvatlanadigan tillar: Rus tili va Ingliz tili")

@dp.message(F.text =="❓ Foyda")
async def foyda_(message: Message):
    await message.answer("""Bu botda ingliz va rus tillaridan o‘zbek tiliga tarjima qilish imkoniyati mavjud, shuning uchun siz istalgan matnni tez va oson tarjima qilishingiz mumkin.”""")


@dp.message(F.text == "🔙 Orqaga")
async def back_handler(message: Message):
    await message.answer("Bosh menyu", reply_markup=menu)

@dp.message()
async def translate_message(message: Message):
    result = translator.translate(message.text, dest='uz')
    await message.answer(f"📘 Tarjima:\n\n{result.text}")

async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())