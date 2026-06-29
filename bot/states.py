from aiogram.fsm.state import StatesGroup, State


class ProductState(StatesGroup):
    category_id = State()
    name = State()
    description = State()

class CategoryState(StatesGroup):
    name = State()
    category_id = State()