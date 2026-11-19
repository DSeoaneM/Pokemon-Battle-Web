from dataclasses import dataclass
from app.models.turn import Turn
from app.models.trainer import Trainer

@dataclass
class Battle:
    participants: list[Trainer]
    turns: list[Turn]
    winner: int

    def attack(self, move_name):
        
    def current_hp(self, participant):

    def is_over():

    def log():