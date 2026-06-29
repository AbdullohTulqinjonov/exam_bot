from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.utils.i18n import gettext as _


def products_button():
    builder = InlineKeyboardBuilder()

    buttons = [
        InlineKeyboardButton(text=_("👕 Clothes"), callback_data="clothes"),
        InlineKeyboardButton(text=_("📱 Electronics"), callback_data="electronics"),
        InlineKeyboardButton(text=_("🍏 Food"), callback_data="food"),
        InlineKeyboardButton(text=_("⬅️ Back"), callback_data="main_menu"),
    ]

    builder.add(*buttons)

    builder.adjust(2, repeat=True)

    return builder.as_markup()

def clothes_button():
    builder = InlineKeyboardBuilder()

    buttons = [
        InlineKeyboardButton(text=_("👕 Shirts"), callback_data="shirts"),
        InlineKeyboardButton(text=_("👖 Jeans"), callback_data="jeans"),
        InlineKeyboardButton(text=_("⬅️ Back"), callback_data="products"),
    ]

    builder.add(*buttons)


    builder.adjust(2, 1)

    return builder.as_markup()

def electronics_button():
    builder = InlineKeyboardBuilder()
    buttons = [
        InlineKeyboardButton(text=_("📱 Smartphones"), callback_data="smartphones"),
        InlineKeyboardButton(text=_("💻 Laptops"), callback_data="laptops"),
        InlineKeyboardButton(text=_("⬅️ Back"), callback_data="products"),
    ]

    builder.add(*buttons)
    builder.adjust(2, 1)
    return builder.as_markup()

def food_button():
    builder = InlineKeyboardBuilder()
    buttons = [
        InlineKeyboardButton(text=_("🍞 Bread"), callback_data="bread"),
        InlineKeyboardButton(text=_("🍫 Candies"), callback_data="candies"),
        InlineKeyboardButton(text=_("⬅️ Back"), callback_data="products"),
    ]

    builder.add(*buttons)
    builder.adjust(2, 1)
    return builder.as_markup()

def language_button():
    builder = InlineKeyboardBuilder()

    buttons = [
        InlineKeyboardButton(text="Uzbek 🇺🇿", callback_data="uzbek"),
        InlineKeyboardButton(text="English 🇬🇧", callback_data="english"),
        InlineKeyboardButton(text=_("⬅️ Back"), callback_data="main_menu"),
    ]
    builder.add(*buttons)

    builder.adjust(2, 1)
    return builder.as_markup()
