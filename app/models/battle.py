from dataclasses import dataclass
import random
from app.models.exceptions import InvalidMoveException, BattleOverException
from app.models.participant import Participant
from app.models.turn import Turn

@dataclass
class Battle:
    participants: list[Participant]
    turns: list[Turn]
    winner: int | None = None

    def attack(self, move_name):
        if self.is_over():
            raise BattleOverException()
        
        selected_move = None
        for move in self.participants[0].pokemon.moves:
            if move_name == move.name:
                selected_move = move
                break

        if selected_move is None:
            raise InvalidMoveException()

        accuracy = selected_move.accuracy
        if accuracy is None:
            accuracy = 100
        hit = random.randint(1, 100) <= accuracy

        damage = 0
        remaining_hp = self.current_hp(1)
        if hit:
            damage = self.calculate_damage(0, 1, selected_move)

            if damage > remaining_hp:
                remaining_hp = 0
            else:
                remaining_hp -= damage

        self.turns.append(Turn(len(self.turns) + 1, 0, selected_move.name, hit, damage, remaining_hp))

        if remaining_hp == 0:
            self.winner = 0
        else:
            rival_moves = self.participants[1].pokemon.moves
            selected_move = rival_moves[random.randint(0, len(rival_moves) - 1)]

            accuracy = selected_move.accuracy
            if accuracy is None:
                accuracy = 100
            hit = random.randint(1, 100) <= accuracy

            damage = 0
            remaining_hp = self.current_hp(0)
            if hit:
                damage = self.calculate_damage(1, 0, selected_move)
                if damage > remaining_hp:
                    remaining_hp = 0
                else:
                    remaining_hp -= damage

            self.turns.append(Turn(len(self.turns) + 1, 1, selected_move.name, hit, damage, remaining_hp))

            if remaining_hp == 0:
                self.winner = 1

    def current_hp(self, participant):
        hp = self.participants[participant].pokemon.max_hp
        for turn in self.turns:
            if turn.attacker != participant:
                hp = turn.remaining_hp
        return hp
    
    def is_over(self):
        if self.current_hp(0) == 0 or self.current_hp(1) == 0:
            return True
        else:
            return False

    def log(self):
        messages = []
        for turn in self.turns:

            defender = None
            if turn.attacker == 0:
                defender = 1
            else:
                defender = 0

            attacker_name = self.participants[turn.attacker].pokemon.name.replace("-", " ").title()
            defender_name = self.participants[defender].pokemon.name.replace("-", " ").title()

            if turn.hit:
                messages.append(f"Turn {turn.number}: {attacker_name} used {turn.move.replace("-", " ").title()}. {defender_name} took {turn.damage} damage and has {turn.remaining_hp} HP left.")
            else:
                messages.append(f"Turn {turn.number}: {attacker_name} used {turn.move.replace("-", " ").title()}. {attacker_name} missed!")

        if self.winner is not None:
            messages.append(f"{self.participants[self.winner].trainer} wins the battle!")

        return messages


    def calculate_damage(self, attacker, defender, move):
        attacker_pokemon = self.participants[attacker].pokemon
        defender_pokemon = self.participants[defender].pokemon
        
        if move.type in attacker_pokemon.types:
            percentage = random.randint(20, 40) / 100
        else:
            percentage = random.randint(15, 30) / 100
        damage = percentage * defender_pokemon.max_hp

        
        attack = 0
        special_attack = 0
        for stat in attacker_pokemon.stats:
            if stat["name"] == "attack":
                attack = stat["value"]
            elif stat["name"] == "special-attack":
                special_attack = stat["value"]

        defense = 0
        special_defense = 0
        for stat in defender_pokemon.stats:
            if stat["name"] == "defense":
                defense = stat["value"]
            elif stat["name"] == "special-defense":
                special_defense = stat["value"]

        damage = damage + ((attack + special_attack) / 2 - (defense + special_defense) / 2) / 5

        damage = int(damage)
        if damage < 1:
            damage = 1
        return damage