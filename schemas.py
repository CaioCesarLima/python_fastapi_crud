from pydantic import BaseModel

class ProdutoCreate(BaseModel):
    cliente: str
    descricao: str 
    valor: float
    status: str

class ProdutoUpdate(BaseModel):
    cliente: str | None = None
    descricao: str | None = None
    valor: float | None = None
    status: str | None = None

class StatusUpdate(BaseModel):
     status: str | None = None


class ProdutoResponse(BaseModel):
    id: int 
    cliente : str
    descricao: str 
    valor: float
    status: str

class Config:
    from_attributes = True
