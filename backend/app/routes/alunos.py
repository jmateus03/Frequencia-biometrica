
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.conexao import SessionLocal
from app.models.aluno import Aluno
from app.schemas.aluno import AlunoCriar, AlunoResposta

router = APIRouter(prefix="/alunos", tags=["Alunos"])


def obter_banco():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[AlunoResposta])
def listar_alunos(db: Session = Depends(obter_banco)):
    return db.query(Aluno).all()


@router.get("/{aluno_id}", response_model=AlunoResposta)
def buscar_aluno(aluno_id: int, db: Session = Depends(obter_banco)):
    aluno = db.query(Aluno).filter(Aluno.id == aluno_id).first()

    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")

    return aluno


@router.post("/", response_model=AlunoResposta, status_code=201)
def cadastrar_aluno(dados: AlunoCriar, db: Session = Depends(obter_banco)):
    aluno = Aluno(
        nome=dados.nome,
        fingerprint_id=dados.fingerprint_id
    )

    db.add(aluno)

    try:
        db.commit()
        db.refresh(aluno)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Esse fingerprint_id já está cadastrado"
        )

    return aluno


@router.put("/{aluno_id}", response_model=AlunoResposta)
def atualizar_aluno(
    aluno_id: int,
    dados: AlunoCriar,
    db: Session = Depends(obter_banco)
):
    aluno = db.query(Aluno).filter(Aluno.id == aluno_id).first()

    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")

    aluno.nome = dados.nome
    aluno.fingerprint_id = dados.fingerprint_id

    try:
        db.commit()
        db.refresh(aluno)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Esse fingerprint_id já está cadastrado"
        )

    return aluno



@router.delete("/{aluno_id}")
def alternar_status_aluno(aluno_id: int, db: Session = Depends(obter_banco)):
    aluno = db.query(Aluno).filter(Aluno.id == aluno_id).first()

    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")

    aluno.ativo = not aluno.ativo

    db.commit()
    db.refresh(aluno)

    return {
        "mensagem": "Status do aluno atualizado com sucesso",
        "ativo": aluno.ativo
    }
