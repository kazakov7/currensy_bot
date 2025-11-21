# 💵 Valyutani tanlash
import requests
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters import Regexp

from data import CURRENCY_FLAGS
from keyboards.inline import main_menu
from loader import dp
from utils import user_lang


@dp.callback_query_handler(lambda c: c.data == "kurs_select")
async def select_currency(call: types.CallbackQuery):
    lang = user_lang.get(call.from_user.id, "uz")

    text = (
        "Valyutani kiriting (masalan: USD, EUR, RUB):"
        if lang == "uz"
        else "Введите валюту (например: USD, EUR, RUB):"
    )

    await call.message.edit_text(text)


# 🔍 Bitta valyuta kursi (3 harfli valyuta kodiga moslash)
@dp.message_handler(Regexp(r"^[A-Za-z]{3}$"))
async def show_currency(msg: types.Message, state: FSMContext):
    lang = user_lang.get(msg.from_user.id, "uz")
    code = msg.text.upper()

    resp = requests.get(f"https://cbu.uz/uz/arkhiv-kursov-valyut/json/{code}/")
    data = resp.json()

    if not data:
        await msg.answer(
            "❌ Bunday valyuta topilmadi."
            if lang == "uz"
            else "❌ Такая валюта не найдена.",
            reply_markup=main_menu(lang)
        )
        return

    item = data[0]
    flag = CURRENCY_FLAGS.get(code, "")
    name = item['CcyNm_UZ'] if lang == "uz" else item['CcyNm_RU']
    rate = item['Rate']
    date = item['Date']

    await msg.answer(
        f"{flag} {name} ({code}) kursi: {rate} so'm\n🗓 Sana: {date}"
        if lang == "uz"
        else f"{flag} {name} ({code}) курс: {rate} сум\n🗓 Дата: {date}",
        reply_markup=main_menu(lang)
    )
