# 📊 TOP 5 kurs
import requests
from aiogram import types

from data import CBU_API_URL, CURRENCY_FLAGS
from keyboards.inline import main_menu
from loader import dp
from utils import user_lang


@dp.callback_query_handler(lambda c: c.data == "kurs_top5")
async def top5_rates(call: types.CallbackQuery):
    lang = user_lang.get(call.from_user.id, "uz")

    resp = requests.get(CBU_API_URL)
    data = resp.json()

    # Eng yuqori 5 ta kurs
    sorted_data = sorted(data, key=lambda x: float(x['Rate']), reverse=True)[:5]

    text = (
        "📊 Eng yuqori 5 ta kurs:\n\n"
        if lang == "uz"
        else "📊 Топ 5 курсов:\n\n"
    )

    for item in sorted_data:
        ccy = item['Ccy']
        flag = CURRENCY_FLAGS.get(ccy, "")
        name = item['CcyNm_UZ'] if lang == "uz" else item['CcyNm_RU']
        rate = item['Rate']

        text += f"{flag} {name} ({ccy}): {rate} so'm\n"

    await call.message.answer(text, reply_markup=main_menu(lang))
