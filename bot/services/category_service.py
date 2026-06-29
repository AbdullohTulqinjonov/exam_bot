from sqlalchemy import insert, select, update

from database.base.base import session
from database.category import Category


def create_category(name:str, category_id:int):
    """
    name: Mapped[str]
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    """

    query = insert(Category).values(name=name, category_id=category_id)

    try:
        session.execute(query)
        session.commit()
        return True
    except Exception as e:
        print(f"[ERROR]: {e}")
        return False

def get_category_id(name:str):
    query = select(Category.id).where(Category.name == name)
    try:
        category_id = session.execute(query).scalar_one_or_none()

        if category_id is None:
            return 0
        return category_id
    except Exception as e:
        print(f"[ERROR]: {e}")
        return 0