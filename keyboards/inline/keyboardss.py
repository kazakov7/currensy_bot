from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def lang_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🇺🇿 O‘zbekcha", callback_data="lang_uz"),
                InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
            ]
        ]
    )


def main_menu(lang="uz"):
    if lang == "uz":
        buttons = [
            [
                InlineKeyboardButton(text="💰 Valyuta kurslari", callback_data="kurs_all")
            ],
            [
                InlineKeyboardButton(text="💸 Asosiy kurslar", callback_data="kurs_asosiy"),
                InlineKeyboardButton(text="📊 TOP 5 kurs", callback_data="kurs_top5"),
            ],
            [
                InlineKeyboardButton(text="💵 Valyutani qo'lda kiritish", callback_data="kurs_select")
            ],
            [
                InlineKeyboardButton(text="💱 Kalkulyator", url="t.me/Wikipediaa_robot/calculstor"),
                InlineKeyboardButton(text="🌐 Tilni o‘zgartirish", callback_data="setting"),
            ],
        ]

    else:  # Russian
        buttons = [
            [
                InlineKeyboardButton(text="💰 Курсы валют", callback_data="kurs_all")
            ],
            [
                InlineKeyboardButton(text="💸 Основные курсы", callback_data="kurs_asosiy"),
                InlineKeyboardButton(text="📊 ТОП 5 курсов", callback_data="kurs_top5"),
            ],
            [
                InlineKeyboardButton(text="💵 Выбрать валюту", callback_data="kurs_select")
            ],
            [
                InlineKeyboardButton(text="💱 Калькулятор", url="t.me/Wikipediaa_robot/calculstor"),
                InlineKeyboardButton(text="🌐 Изменить язык", callback_data="setting"),
            ],
        ]

    return InlineKeyboardMarkup(inline_keyboard=buttons)
