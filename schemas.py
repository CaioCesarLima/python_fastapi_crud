from pydantic import BaseModel

class ServiceCreate(BaseModel):
    cliente: str 
    descricao: str
    valor: float
    status: str

class ServiceUpdade(BaseModel):
    descricao: str | None = None
    valor: float | None = None
    status: str | None = None

class StatusUpdade(BaseModel):
    status: str | None = None
    
class ServiceResponse(BaseModel):
    id: int
    cliente: str 
    descricao: str
    valor: float
    status: str

    class Config:
        from_attributes = True

class StatusResponse(BaseModel):
    status: str 

    class Config:
        from_attributes = True