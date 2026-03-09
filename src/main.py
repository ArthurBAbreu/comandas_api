#Arthur Barbosa Abreu

from fastapi import FastAPI
from settings import HOST, PORT, RELOAD
import uvicorn

# Importando os roteadores das pastas corretas
from routers import FuncionarioRouter, ClienteRouter, ProdutoRouter

app = FastAPI(title="API Pastelaria do Zé")

# Incluindo as rotas no aplicativo principal
app.include_router(FuncionarioRouter.router)
app.include_router(ClienteRouter.router)
app.include_router(ProdutoRouter.router)

@app.get("/", tags=["Root"])
def root():
    return {
        "detail": "API Pastelaria do Zé ativa",
        "Swagger": "http://127.0.0.1:8000/docs",
        "ReDoc": "http://127.0.0.1:8000/redoc"
    }

if __name__ == "__main__":
    uvicorn.run('main:app', host=HOST, port=int(PORT), reload=RELOAD)