class InvalidMoveException(Exception):
    def __init__(self):
        super().__init__(f"Selected move is not part of your Pokémon moveset")

class BattleOverException(Exception):
    def __init__(self):
        super().__init__("The battle is already over")