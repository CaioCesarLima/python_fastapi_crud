from fastapi import FastAPI, Depends, HTTPException
from schemas import ServiceCreate, ServiceResponse, ServiceUpdade , StatusUpdade , StatusResponse
from typing import List
from database import get_db
from sqlalchemy.orm import Session
from models import Service

app = FastAPI(title="Crud Avaliação")

@app.get("/")
def root():
    return "inicial"


@app.get("/health")
def health():
    return True


# 1. POST /ordens. Criar um novo serviço
@app.post("/ordens")
def add_service(service: ServiceCreate, db: Session = Depends(get_db)):
    new_service = Service(**service.model_dump())
    db.add(new_service)
    db.commit()
    db.refresh(new_service)
    return new_service



# 2. GET /ordens. Lista todas as ordens de serviço.
@app.get("/ordens", response_model=List[ServiceResponse])
def List_services(db: Session = Depends(get_db)):
    services = db.query(Service).all()
    return services



# 3. GET /ordens/:id. Retorna uma ordem específica pelo ID.
@app.get("/ordens{orden_id}", response_model=ServiceResponse)
def view_services (service_id: int, db:Session = Depends(get_db)):
    service = db.query(Service).filter(Service.id == service_id).first()

    if not service:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    
    return service


# 4. Atualiza **dados** de uma ordem de serviço (exceto o `id`) PUT /ordens/:id.
@app.put("/ordens/{orden_id}", response_model=ServiceUpdade)
def updade_service(orden_id: int, service_model: ServiceUpdade, db: Session = Depends(get_db)):
    service = db.query(Service).filter(Service.id == orden_id).first()

    if not service:
        raise HTTPException(status_code=404 , detail="Serviço não encontrado")
    
    dados_atualizados = service_model.model_dump(exclude_unset=True)
    for campo, valor in dados_atualizados.items():
        setattr(service, campo, valor)

    db.commit()
    db.refresh(service)
    return service    


# 5. Remove uma ordem de serviço. DELETE /ordens/:id
@app.delete("/ordens{orden_id}", status_code=204)
def delete_produtos(orden_id: int, db: Session = Depends(get_db)):
    service = db.query(Service).filter(Service.id == orden_id).first()
    if not service:
        raise HTTPException(status_code=404, detail="Serviço não encontrado")
    
    db.delete(service)
    db.commit()
    return None



# 6. Atualiza **somente o status** de uma OS. PUT /ordens/:id/status
@app.put("/ordens/status/{orden_id}", response_model=StatusResponse)
def updade_status(orden_id: int, service_model: StatusUpdade, db: Session = Depends(get_db)):
    status = db.query(Service).filter(Service.id == orden_id).first()

    if not status:
        raise HTTPException(status_code=404 , detail="Serviço não encontrado")
    
    dados_atualizados = service_model.model_dump(exclude_unset=True)
    p1 = "Aberto"
    p2 = "Em andamento"
    p3 = "Finalizado"
    
    if dados_atualizados["status"] == p1 or dados_atualizados["status"] == p2 or dados_atualizados["status"] == p3:
        setattr(status,"status", dados_atualizados["status"])

    else:
        raise HTTPException(status_code=404 , detail="Serviço não encontrado")

    db.commit()
    db.refresh(status)
    return status