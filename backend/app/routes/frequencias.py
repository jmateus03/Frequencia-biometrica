
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from zoneinfo import ZoneInfo

from app.database.conexao import SessionLocal
from app.models.aluno import Aluno
from app.models.frequencia import Frequencia
from app.schemas.frequencia import FrequenciaCriar, FrequenciaResposta

router = APIRouter(prefix="/frequencias", tags=["Frequências"])


def obter_banco():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=FrequenciaResposta, status_code=201)
def registrar_frequencia(
    dados: FrequenciaCriar,
    db: Session = Depends(obter_banco)
):
    aluno = db.query(Aluno).filter(
        Aluno.fingerprint_id == dados.fingerprint_id
    ).first()

    if not aluno:
        raise HTTPException(
            status_code=404,
            detail="Digital não cadastrada"
        )

    if not aluno.ativo:
        raise HTTPException(
            status_code=403,
            detail="Aluno desativado"
        )

    agora = datetime.now(ZoneInfo("America/Fortaleza"))
    data_atual = agora.date()
    horario_atual = agora.strftime("%H:%M")

    frequencia_existente = db.query(Frequencia).filter(
        Frequencia.aluno_id == aluno.id,
        Frequencia.data == data_atual
    ).first()

    if frequencia_existente:
        raise HTTPException(
            status_code=409,
            detail="Frequência já registrada hoje"
        )

    frequencia = Frequencia(
        aluno_id=aluno.id,
        nome=aluno.nome,
        data=data_atual,
        horario=horario_atual
    )

    db.add(frequencia)
    db.commit()
    db.refresh(frequencia)

    return frequencia

@router.get("/", response_model=list[FrequenciaResposta])
def listar_frequencias(db: Session = Depends(obter_banco)):
    return db.query(Frequencia).all()