from fastapi import FastAPI, Depends, HTTPException
from schemas import ProdutoCreate, ProdutoResponse, ProdutoUpdate, StatusUpdate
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

@app.get("/ordens/{id}", response_model=ProdutoResponse)
def mostrar_servico(id: int,db: Session = Depends(get_db) ):
    servico = db.query(Produto).filter(Produto.id == id).first()

    if not servico:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    return servico


@app.post("/ordens")
def add_servico(servico : ProdutoCreate, db: Session = Depends(get_db)):
    novo_servico = Produto(**servico.model_dump())
    db.add(novo_servico)
    db.commit()
    db.refresh(novo_servico)
    return novo_servico

@app.put("/ordens/{id}", response_model= ProdutoResponse)
def atualizar_produto(id: int, produto_model:ProdutoUpdate, db: Session = Depends(get_db)):
    servico = db.query(Produto).filter(Produto.id == id ).first()

    if not servico:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    dados_atualizado = produto_model.model_dump(exclude_unset=True)
    for campo, valor in dados_atualizado.items():
        setattr(servico,campo,valor)

    db.commit()
    db.refresh(servico)
    return servico

@app.put("/ordens/{id}/status", response_model= ProdutoResponse)
def atualizar_produto(id: int, produto_model:StatusUpdate, db: Session = Depends(get_db)):
    servico = db.query(Produto).filter(Produto.id == id ).first()

    if not servico:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
 
    lista_status = ["aberta","em andamento","finalizada"]

    dados_atualizados = produto_model.model_dump(exclude_unset=True)
    print(dados_atualizados)

    if dados_atualizados["status"] in lista_status:
        setattr(servico,"status",dados_atualizados["status"])
    else:
        raise HTTPException(status_code=404, detail="Status invalido")

    db.commit()
    db.refresh(servico)
    return servico

@app.delete("/ordens/{id}",status_code=204)
def deletar_ordem(id: int, db: Session = Depends(get_db)):
    servico = db.query(Produto).filter(Produto.id == id).first()
    if not servico:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")

    db.delete(servico)
    db.commit()
    return None
