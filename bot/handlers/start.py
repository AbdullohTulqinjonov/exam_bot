from aiogram import F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from aiogram.utils.i18n import gettext as _, I18n

from bot.buttons.reply_button import menu_button
from bot.buttons.inline_button import language_button
from bot.dispatcher import dp


@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    text = _("🏠 Main menu:")

    await message.answer(text, reply_markup=menu_button())


@dp.callback_query(F.data == "main_menu")
async def command_start_handler(query: CallbackQuery) -> None:
    text = _("🏠 Main menu:")
    await query.message.answer(text, reply_markup=menu_button())

@dp.message(F.text == "🈳 Languages")
async def command_start_handler(message: Message) -> None:
    text = _("🈳 Choose the language:")
    await message.answer(text, reply_markup=language_button())


@dp.callback_query(F.data.in_({"uzbek", "english"}))
async def language_change_handler(query:CallbackQuery, state:FSMContext, i18n:I18n):
    language_map = {
        "uzbek": "uz",
        "english": "en",
    }

    language_code = language_map.get(str(query.data))
    await state.update_data({"locale": language_code})
    i18n.current_locale = language_code
    await query.message.answer(_("🎉 Language changed successfully!"), reply_markup=ReplyKeyboardRemove())