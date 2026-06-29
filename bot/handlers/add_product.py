from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.utils.i18n import gettext as _
from bot.dispatcher import dp
from bot.services.product_service import create_product
from bot.states import ProductState


@dp.message(Command("add_product"))
async def add_product(message: Message, state: FSMContext):
    await state.clear()

    # DESIGNED ONLY FOR ME, I'm USING my tg id
    is_admin = message.from_user.id == 6476188560

    if not is_admin:
        await message.answer(_("🙅‍♂️ Unless you are an administrator, you cannot create products"))

    await state.set_state(ProductState.category_id)
    await message.answer(_("🆔 Enter a category id"), reply_markup=ReplyKeyboardRemove())

@dp.message(ProductState.category_id)
async def category_id_handler(message: Message, state: FSMContext):
    category_id = int(str(message.text))

    await state.set_data({"category_id": category_id})
    await state.set_state(ProductState.name)
    await message.answer(_("😎 Cool! Now enter a product name"))


@dp.message(ProductState.name)
async def name_handler(message: Message, state: FSMContext):
    name = str(message.text)

    await state.update_data({"name": name})
    await state.set_state(ProductState.description)
    await message.answer(_("🔥 Great! It is time to enter a product description"))

@dp.message(ProductState.description)
async def name_handler(message: Message, state: FSMContext):
    description = str(message.text)

    await state.update_data({"description": description})

    data = await state.get_data()

    category_id = data["category_id"]
    name = data["name"]

    is_created = create_product(category_id, name, description)

    if not is_created:
        await message.answer("Something went wrong :(\nPlease try again later.")
        return

    await message.answer(_("🎉 Product created successfully!"))
    await state.clear()



