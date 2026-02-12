from pydantic import BaseModel
from typing import List, Optional

class Odds1x2(BaseModel):
    casa: float
    empate: float
    fora: float

class CasaResultado(BaseModel):
    casa: str
    link: str
    odds_1x2: Optional[Odds1x2] = None
    raw_sample: Optional[list[str]] = None

class Jogo(BaseModel):
    data: str
    casas: List[CasaResultado]
