from aiogram import F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.utils.i18n import gettext as _, lazy_gettext as __

from bot.buttons.reply_button import menu_button
from bot.dispatcher import dp


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    text = _("🏠 Main menu:")

    await message.answer(text, reply_markup=menu_button())


@dp.callback_query(F.data == "main_menu")
async def command_start_handler(query: CallbackQuery) -> None:
    text = _("🏠 Main menu:")
    await query.message.answer(text, reply_markup=menu_button())


