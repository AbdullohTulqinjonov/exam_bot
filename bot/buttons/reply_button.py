from aiogram.types import KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.utils.i18n import gettext as _


def menu_button():

    builder = ReplyKeyboardBuilder()

    buttons = [
        KeyboardButton(text=_("📦 Products Section")),
        KeyboardButton(text=_("📞 Contact Us")),
        KeyboardButton(text=_("🈳 Languages")),
    ]

    builder.add(*buttons)

    builder.adjust(2, 1)

    return builder.as_markup(resize_keyboard=True)
