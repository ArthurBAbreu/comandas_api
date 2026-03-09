#Arthur Barbosa Abreu

from pydantic import BaseModel
from typing import Optional

class Produto(BaseModel):
    id: Optional[int] = None
    nome: str
    descricao: str
    foto: str # No slide pede BLOB, mas para a API usamos a string (Base64 ou URL)
    valor_unitario: float