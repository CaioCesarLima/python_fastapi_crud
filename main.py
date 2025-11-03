from fastapi import FastAPI, Depends, HTTPException
from schemas import ProdutoCreate, ProdutoResponse, ProdutoUpdate
from typing import List
from database import get_db
from sqlalchemy.orm import Session

from models import Produto

app = FastAPI(title="Gerenciador de Oficina")

@app.get("/")
def root():
    return "inicial"

@app.get("/health")
def health():
    return True

@app.get("/ordens", response_model=List[ProdutoResponse])
def listar_servicos(db: Session = Depends(get_db)):
    servicos = db.query(Produto).all()
    return servicos

@app.get("/ordens/{id}", response_model=List[ProdutoResponse])
def listar_servico(id: int,db: Session = Depends(get_db) ):
    produto = db.query(Produto).filter(Produto.id == id).first()

    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    return produto


@app.post("/ordens")
def add_servico(servico : ProdutoCreate, db: Session = Depends(get_db)):
    novo_servico = Produto(**servico.model_dump())
    db.add(novo_servico)
    db.commit()
    db.refresh(novo_servico)
    return novo_servico
