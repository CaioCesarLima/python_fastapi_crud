from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base
from database import engine 


class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    cliente = Column(String, index=True, nullable=False)
    descricao = Column(String, nullable=False)
    valor = Column(Float, nullable=False)
    status = Column(String,nullable=False)

Base.metadata.create_all(engine)