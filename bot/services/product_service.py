from sqlalchemy import insert, select, delete, update

from bot.services.category_service import get_category_id
from database.base.base import session
from database.product import Product


def create_product(category_id:int, name:str, description:str):
    """
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    name: Mapped[str] = mapped_column(nullable=False)
    description: Mapped[str] = mapped_column(nullable=True)
    """

    query = insert(Product).values(category_id=category_id, name=name, description=description)

    try:
        session.execute(query)
        session.commit()

        return True
    except Exception as e:
        print(f"[ERROR]: {e}")
        return False


def get_items(category_name:str):
    category_id = get_category_id(category_name)
    query = select(Product).where(Product.category_id == category_id)

    try:
        shirts = session.execute(query).scalars().all()

        if shirts is None:
            return []
        return shirts
    except Exception as e:
        print(f"[ERROR]: {e}")
        return []

def get_jeans():
    category_id = get_category_id("Jeans")
    query = select(Product).where(Product.category_id == category_id)

    try:
        shirts = session.execute(query).scalars().all()

        if shirts is None:
            return []
        return shirts
    except Exception as e:
        print(f"[ERROR]: {e}")
        return []