import requests
from aiogram import types
from aiogram.dispatcher import FSMContext

from data import CURRENCY_FLAGS
from keyboards.inline import main_menu
from loader import dp
from utils import user_lang, today


def get_8_currencies():
    """CBU API dan 8 ta valyutani olib keladi."""
    currency_list = ["USD", "EUR", "RUB", "KRW", "JPY", "CNY", "KZT", "TRY"]

    results = {}

    for code in currency_list:
        url = f"https://cbu.uz/uz/arkhiv-kursov-valyut/json/{code}/"
        resp = requests.get(url)

        if resp.status_code == 200:
            data = resp.json()
            if data:
                item = data[0]
                results[code] = {
                    "code": code,
                    "rate": item["Rate"],
                    "uz": item["CcyNm_UZ"],
                    "ru": item["CcyNm_RU"],
                    "date": item["Date"]
                }
        else:
            results[code] = None

    return results


@dp.callback_query_handler(lambda c: c.data == "kurs_asosiy")
async def send_10_currencies(call: types.CallbackQuery, state: FSMContext):
    """Olingan 8 ta valyutani foydalanuvchiga yuboradi."""

    await call.answer("So'rov yuborildi. Iltimos ozgina kutib turing...", show_alert=True)

    lang = user_lang.get(call.from_user.id, "uz")
    data = get_8_currencies()

    text = (
        f"📅 Bugungi sana: {today}\n"
        if lang == "uz"
        else f"📅 Сегодняшняя дата: {today}\n"
    )

    text += (
        "📊 *Asosiy 8 ta valyuta kursi:*\n\n"
        if lang == "uz"
        else "📊 *Курс основных 8 валют:*\n\n"
    )

    for code, item in data.items():
        flag = CURRENCY_FLAGS.get(code, "")

        if item:
            name = item["uz"] if lang == "uz" else item["ru"]
            text += (
                f"{flag} *{code}* — {name}\n"
                f"1-{code} ♻️ {item['rate']} so'm\n\n"
            )
        else:
            text += (
                f"❌ {code} bo‘yicha ma'lumot yo‘q\n\n"
                if lang == "uz"
                else f"❌ Нет данных по {code}\n\n"
            )



    await call.message.answer(
        text,
        parse_mode="Markdown",
        reply_markup=main_menu(lang)
    )
