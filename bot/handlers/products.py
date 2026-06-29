from aiogram import F
from aiogram.types import Message, CallbackQuery
from aiogram.utils.i18n import gettext as _, lazy_gettext as __
from bot.buttons.inline_button import products_button, clothes_button, electronics_button, food_button
from bot.dispatcher import dp
from bot.services.product_service import get_items


@dp.message(F.text == __("📦 Products Section"))
async def products_handler(message: Message):
    await message.answer(_("📦 Products Section:"), reply_markup=products_button())
    await message.bot.delete_message(message.chat.id, message.message_id)

@dp.callback_query(F.data == "products")
async def products_handler_q(query: CallbackQuery):
    await query.message.answer(_("📦 Products Section:"), reply_markup=products_button())



@dp.callback_query(F.data == "clothes")
async def clothes_handler(query: CallbackQuery):
    await query.message.answer(_("👕 Clothes"), reply_markup=clothes_button())


@dp.callback_query(F.data == "electronics")
async def electronics_handler(query: CallbackQuery):
    await query.message.answer(_("📱 Electronics"), reply_markup=electronics_button())

@dp.callback_query(F.data == "food")
async def food_handler(query: CallbackQuery):
    await query.message.answer(_("🍏 Food"), reply_markup=food_button())



@dp.callback_query(F.data == "shirts")
async def shirts_handler(query: CallbackQuery):

    items = get_items("Shirts")

    for item in items:
        await query.message.answer(f"<b>{item.name}</b>\n{item.description}", parse_mode="HTML" )


@dp.callback_query(F.data == "jeans")
async def jeans_handler(query: CallbackQuery):

    items = get_items("Jeans")

    for item in items:
        await query.message.answer(f"<b>{item.name}</b>\n{item.description}", parse_mode="HTML" )


@dp.callback_query(F.data == "smartphones")
async def jeans_handler(query: CallbackQuery):

    items = get_items("Smartphones")

    for item in items:
        await query.message.answer(f"<b>{item.name}</b>\n{item.description}", parse_mode="HTML" )

@dp.callback_query(F.data == "laptops")
async def jeans_handler(query: CallbackQuery):

    items = get_items("Laptops")

    for item in items:
        await query.message.answer(f"<b>{item.name}</b>\n{item.description}", parse_mode="HTML" )

@dp.callback_query(F.data == "bread")
async def jeans_handler(query: CallbackQuery):

    items = get_items("Bread")

    for item in items:
        await query.message.answer(f"<b>{item.name}</b>\n{item.description}", parse_mode="HTML" )

@dp.callback_query(F.data == "candies")
async def jeans_handler(query: CallbackQuery):

    items = get_items("Sweet")

    for item in items:
        await query.message.answer(f"<b>{item.name}</b>\n{item.description}", parse_mode="HTML" )



