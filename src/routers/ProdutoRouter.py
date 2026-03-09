#Arthur Barbosa Abreu

from fastapi import APIRouter
from domain.entities.Produto import Produto

router = APIRouter()

@router.get("/produto/", tags=["Produto"], status_code=200)
def get_produto():
    return {"msg": "Listagem de todos os produtos executada"}

@router.get("/produto/{id}", tags=["Produto"], status_code=200)
def get_produto_id(id: int):
    return {"msg": "Busca de produto por ID executada", "id": id}

@router.post("/produto/", tags=["Produto"], status_code=200)
def post_produto(p: Produto):
    return {"msg": "Produto criado com sucesso", "dados": p}

@router.put("/produto/{id}", tags=["Produto"], status_code=200)
def put_produto(id: int, p: Produto):
    return {"msg": "Produto atualizado com sucesso", "id": id, "dados": p}

@router.delete("/produto/{id}", tags=["Produto"], status_code=200)
def delete_produto(id: int):
    return {"msg": "Produto excluído com sucesso", "id": id}