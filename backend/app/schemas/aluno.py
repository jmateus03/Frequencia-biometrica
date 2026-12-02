
from pydantic import BaseModel, ConfigDict


class AlunoCriar(BaseModel):
    nome: str
    fingerprint_id: int | None = None


class AlunoResposta(BaseModel):
    id: int
    nome: str
    fingerprint_id: int | None
    ativo: bool

    model_config = ConfigDict(from_attributes=True)
