
from sqlalchemy import Column, Integer, String, Date, ForeignKey
from app.database.conexao import Base


class Frequencia(Base):
    __tablename__ = "frequencias"

    id = Column(Integer, primary_key=True, index=True)
    aluno_id = Column(Integer, ForeignKey("alunos.id"), nullable=False)
    nome = Column(String, nullable=False)
    data = Column(Date, nullable=False)
    horario = Column(String(5), nullable=False)
