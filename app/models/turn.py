from dataclasses import dataclass

@dataclass
class Turn:
    number: int
    attacker: int
    move: str
    hit: bool
    damage: int
    remaining_hp: int