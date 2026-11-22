from dataclasses import dataclass
import random
from typing import ClassVar
from app.models.participant import Participant
from app.models.turn import Turn

@dataclass
class Battle:
    participants: list[Participant]
    turns: list[Turn]
    winner: int
    log: ClassVar[list[str]]

    def attack(self, move_name):
        selected_move = None
        for move in self.participants[0].pokemon.moves:
            if move_name == move.name:
                selected_move = move
                break

        if selected_move.accuracy is None:
            selected_move.accuray = 100
        hit = random.randint(0, 100) < selected_move.accuracy

        if hit:
            damage = (random.randint(15, 31) / 100) * self.participants[1].pokemon.stats["hp"]
            if damage > self.turns[len(self.turns) - 2].remaining_hp:
                self.turns[len(self.turns) - 2].remaining_hp = 0
            else:
                self.turns[len(self.turns) - 2].remaining_hp -= damage

        if self.turns[len(self.turns) - 1].remaining_hp == 0:
            self.log.append("Game over")
        else:
            selected_move = random.randint(0, 4)
            self.participants[1].pokemon.moves[selected_move]
        
            if selected_move.accuracy is None:
                selected_move.accuray = 100
                hit = random.randint(0, 100) < selected_move.accuracy
            
            if hit:
                damage = (random.randint(15, 31) / 100) * self.participants[0].pokemon.stats["hp"]
                if damage > self.turns[len(self.turns) - 2].remaining_hp:
                    self.turns[len(self.turns) - 2].remaining_hp = 0
                else:
                    self.turns[len(self.turns) - 2].remaining_hp -= damage


    def current_hp(self, participant):
        return self.participants[participant]
    
    def is_over(self):
        if self.turns[len(self.turns) - 1].remaining_hp == 0:
            return True
        else:
            return False

    def log(self):
        return "\n".join(self.log)