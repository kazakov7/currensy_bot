import datetime
from aiogram import types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from loader import dp
from keyboards.inline import main_menu, lang_keyboard

user_lang = {}  # user_id -> 'uz' or 'ru'
today = datetime.datetime.now().strftime("%d.%m.%Y")

# Matnlar
texts = {
    "uz": {
        "choose_lang": "Tilni tanlang:",
        "lang_changed": "Til muvaffaqiyatli o‘zgartirildi!"
    },
    "ru": {
        "choose_lang": "Выберите язык:",
        "lang_changed": "Язык успешно изменен!"
    }
}

# === Sozlamalar (til tanlash menyusi) ===
@dp.callback_query_handler(lambda c: c.data == "setting")
async def settings_handler(call: types.CallbackQuery):
    lang = user_lang.get(call.from_user.id, "uz")
    t = texts[lang]

    markup = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿 O‘zbek tili", callback_data="lang_uz"),
            InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru")
        ]
    ])
    await call.message.edit_text(t["choose_lang"], reply_markup=markup)


# === Tilni o‘zgartirish handler ===
@dp.callback_query_handler(lambda c: c.data.startswith("lang_"))
async def change_language(call: types.CallbackQuery):
    lang = call.data.split("_")[1]
    user_lang[call.from_user.id] = lang  # tilni saqlab qo‘yamiz
    t = texts[lang]
    await call.message.edit_text(
        text=f"Assalomu alaykum {call.from_user.full_name}!\n"
             f"🤖 Ushbu bot valyuta kurslarini hisoblaydi.\n"
             f"💵 Ma'lumotlar O'zbekiston Markaziy Banki tomonidan olinadi.\n"
             f"📊 Tez va ishonchli!" if lang == "uz" else
        f"Здравствуйте, {call.from_user.full_name}!\n"
        f"🤖 Этот бот рассчитывает курсы валют.\n"
        f"💵 Данные получаются от Центрального банка Узбекистана.\n"
        f"📊 Быстро и надежно!",
        reply_markup=main_menu(lang)
    )


