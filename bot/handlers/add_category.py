from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.utils.i18n import gettext as _
from bot.dispatcher import dp
from bot.services.category_service import create_category
from bot.states import CategoryState


@dp.message(Command("add_category"))
async def add_category(message: Message, state: FSMContext):
    await state.clear()

    # DESIGNED ONLY FOR ME, I'm USING my tg id
    is_admin = message.from_user.id == 6476188560

    if not is_admin:
        await message.answer(_("🙅‍♂️ Unless you are an administrator, you cannot create categories"))

    await state.set_state(CategoryState.name)
    await message.answer(_("🏷️ Enter a category name"), reply_markup=ReplyKeyboardRemove())

@dp.message(CategoryState.name)
async def name_handler(message: Message, state: FSMContext):
    name = str(message.text)

    await state.set_data({"name": name})
    await state.set_state(CategoryState.category_id)
    await message.answer(_("🔥 Cool! Now enter a category id"))


@dp.message(CategoryState.category_id)
async def name_handler(message: Message, state: FSMContext):
    category_id = int(str(message.text))

    await state.update_data({"category_id": category_id})

    data = await state.get_data()

    name = data["name"]

    is_created = create_category(name, category_id)

    if not is_created:
        await message.answer("Something went wrong :(\nPlease try again later.")
        return

    await message.answer(_("🎉 Category created successfully!"))
    await state.clear()