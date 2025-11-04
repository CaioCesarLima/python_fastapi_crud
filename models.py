from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base
from database import engine

class Service(Base):
    __tablename__ = "OrdemServico"

    id = Column(Integer, primary_key=True, index=True)
    cliente = Column(String, index=True, nullable=True)
    descricao = Column(String, nullable=True)
    valor = Column(Float, nullable=True)
    status = Column(Integer, nullable=True)

Base.metadata.create_all(engine)