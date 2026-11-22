from dataclasses import dataclass
from app.models.move import Move

@dataclass
class PokemonContendant:
    id: int
    name: str
    types: list[str]
    stats: list[dict]
    moves: list[Move]
    max_hp: int