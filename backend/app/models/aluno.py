
from sqlalchemy import Column, Integer, String, Boolean
from app.database.conexao import Base


class Aluno(Base):
    __tablename__ = "alunos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    fingerprint_id = Column(Integer, unique=True, nullable=True)
    ativo = Column(Boolean, default=True)
