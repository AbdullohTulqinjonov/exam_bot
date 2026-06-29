from sqlalchemy import ForeignKey
from sqlalchemy.orm import mapped_column, Mapped
from database.base.base import Base


class Category(Base):
    __tablename__ = "categories"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))