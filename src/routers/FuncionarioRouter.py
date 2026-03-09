#Arthur Barbosa Abreu

from fastapi import APIRouter
from domain.entities.Funcionario import Funcionario 

router = APIRouter()

@router.get("/funcionario/", tags=["Funcionário"], status_code=200)
def get_funcionario():
    return {"msg": "Listagem de todos os funcionários executada"}

@router.get("/funcionario/{id}", tags=["Funcionário"], status_code=200)
def get_funcionario_id(id: int):
    return {"msg": "Busca de funcionário por ID executada", "id": id}

@router.post("/funcionario/", tags=["Funcionário"], status_code=200)
def post_funcionario(f: Funcionario):
    return {"msg": "Funcionário criado com sucesso", "dados": f}

@router.put("/funcionario/{id}", tags=["Funcionário"], status_code=200)
def put_funcionario(id: int, f: Funcionario):
    return {"msg": "Funcionário atualizado com sucesso", "id": id, "dados": f}

@router.delete("/funcionario/{id}", tags=["Funcionário"], status_code=200)
def delete_funcionario(id: int):
    return {"msg": "Funcionário excluído com sucesso", "id": id}