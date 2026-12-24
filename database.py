from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Record(Base):
    __tablename__ = 'records'
    id      = Column(Integer, primary_key=True)
    culture = Column(String)
    year    = Column(Integer)
    area    = Column(Float)
    yield_  = Column(Float)
    volume  = Column(Float)
    waste   = Column(Float)
    seeds   = Column(Float)
    sales   = Column(Float)

engine  = create_engine('sqlite:///sales_plan.db')
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()

CULTURES = {
    'Подсолнечник': 0.2,
    'Ячмень': 2.9,
    'Пшеница': 2.5
}