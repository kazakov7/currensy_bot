# 💰 Barcha valyuta kurslari (bayroqli)
import requests
from aiogram import types
from aiogram.dispatcher import FSMContext

from data import CBU_API_URL, CURRENCY_FLAGS
from keyboards.inline import main_menu
from loader import dp
from utils import user_lang, today


@dp.callback_query_handler(lambda c: c.data == "kurs_all")
async def all_rates(call: types.CallbackQuery, state: FSMContext):
    lang = user_lang.get(call.from_user.id, "uz")

    resp = requests.get(CBU_API_URL)
    data = resp.json()
    filtr_data = [val for val in data if val["Ccy"] != "ILS"]

    # Matn
    if lang == "uz":
        text = f"📅 Bugungi sana: {today}\n"
        text += "💰 Valyuta kurslari:\n\n"
    else:
        text = f"📅 Сегодняшняя дата: {today}\n"
        text += "💰 Курсы валют:\n\n"

    for item in filtr_data[:50]:
        ccy = item["Ccy"]
        flag = CURRENCY_FLAGS.get(ccy, "")
        name = item['CcyNm_UZ'] if lang == "uz" else item['CcyNm_RU']
        rate = item['Rate']

        text += f"{flag} {name} ({ccy}): {rate} so'm\n"

    # Eski xabarni o‘chirish
    try:
        await call.message.delete()
    except:
        pass

    # Yangi xabar
    await call.message.answer(text, reply_markup=main_menu(lang))
