#Arthur Barbosa Abreu

from pydantic import BaseModel
from typing import Optional

class Funcionario(BaseModel):
    id: Optional[int] = None
    nome: str
    cpf: str
    matricula: str
    telefone: str
    grupo: int
    senha: str