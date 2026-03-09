#Arthur Barbosa Abreu

from pydantic import BaseModel
from typing import Optional

class Cliente(BaseModel):
    id: Optional[int] = None
    nome: str
    cpf: str
    telefone: str