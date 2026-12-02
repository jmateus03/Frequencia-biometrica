
from fastapi import FastAPI

from app.database.conexao import engine, Base

from app.models.aluno import Aluno
from app.models.frequencia import Frequencia

from app.routes.alunos import router as alunos_router
from app.routes.frequencias import router as frequencias_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Sistema de Controle de Frequência",
    description="API do Sistema de Frequência Biométrica",
    version="1.0.0"
)


app.include_router(alunos_router)
app.include_router(frequencias_router)


@app.get("/")
def inicio():
    return {
        "mensagem": "API do Sistema Biométrico funcionando!"
    }


@app.get("/status")
def status():
    return {
        "status": "online"
    }
