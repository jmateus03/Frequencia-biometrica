
from pydantic import BaseModel, ConfigDict
from datetime import date


class FrequenciaCriar(BaseModel):
    fingerprint_id: int


class FrequenciaResposta(BaseModel):
    id: int
    aluno_id: int
    nome: str
    data: date
    horario: str

    model_config = ConfigDict(from_attributes=True)
