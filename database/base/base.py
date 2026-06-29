from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

engine = create_engine("postgresql+psycopg2://postgres:1@db:5432/module5_exam_bot")


class Base(DeclarativeBase):
    pass


metadata = Base.metadata

session = Session(engine)
