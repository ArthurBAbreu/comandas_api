#Arthur Barbosa Abreu

from fastapi import APIRouter
from domain.entities.Cliente import Cliente 

router = APIRouter()

@router.get("/cliente/", tags=["Cliente"], status_code=200)
def get_cliente():
    return {"msg": "Listagem de todos os clientes executada"}

@router.get("/cliente/{id}", tags=["Cliente"], status_code=200)
def get_cliente_id(id: int):
    return {"msg": "Busca de cliente por ID executada", "id": id}

@router.post("/cliente/", tags=["Cliente"], status_code=200)
def post_cliente(c: Cliente):
    return {"msg": "Cliente criado com sucesso", "dados": c}

@router.put("/cliente/{id}", tags=["Cliente"], status_code=200)
def put_cliente(id: int, c: Cliente):
    return {"msg": "Cliente atualizado com sucesso", "id": id, "dados": c}

@router.delete("/cliente/{id}", tags=["Cliente"], status_code=200)
def delete_cliente(id: int):
    return {"msg": "Cliente excluído com sucesso", "id": id}