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

    def weight_category(self):
        if self.weight > 4000:
            return "Super Heavy"
        elif self.weight > 1000:
            return "Heavy"
        elif self.weight > 500:
            return "Normal"
        elif self.weight > 100:
            return "Light"
        else:
            return "Super Light"