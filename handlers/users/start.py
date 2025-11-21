from aiogram import types
from loader import dp
from keyboards.inline import lang_keyboard

@dp.message_handler(commands=["start"])
async def bot_start(message: types.Message):
    await message.answer(f"Salom, {message.from_user.full_name}!")
    await message.answer(
        "Tilni tanlang / Выберите язык:",
        reply_markup=lang_keyboard()
    )
