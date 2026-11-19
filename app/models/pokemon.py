from dataclasses import dataclass
from app.models.move import Move

@dataclass
class Pokemon:
    id: int
    name: str
    types: list[str]
    weight: int
    height: int
    sprites: dict
    stats: list[dict]
    moves: list[Move]
