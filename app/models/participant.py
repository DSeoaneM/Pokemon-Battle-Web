from dataclasses import dataclass
from app.models.pokemon_contendant import PokemonContendant

@dataclass
class Participant:
    trainer: str
    pokemon: PokemonContendant