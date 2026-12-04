import random
from app.models.battle import Battle
from app.models.participant import Participant
from app.models.pokemon_contendant import PokemonContendant
from app.repositories.pokemon_repository import get_pokemons, get_pokemon_by_id, get_pokemon_by_name, filter_by_name, filter_by_types, filter_by_stats, filter_by_move_type

def get_pokemons_service():
    return get_pokemons()

def get_pokemon_by_id_service(id):
    return get_pokemon_by_id(id)

def get_pokemon_by_name_service(name):
    return get_pokemon_by_name(name)

def filter_by_name_service(pokemon_list, pokemon_name):
    return filter_by_name(pokemon_list, pokemon_name)

def filter_by_types_service(pokemon_list, pokemon_type):
    return filter_by_types(pokemon_list, pokemon_type)

def filter_by_stats_service(pokemon_list, pokemon_stat):
    return filter_by_stats(pokemon_list, pokemon_stat)

def filter_by_move_type_service(pokemon_list, move_type):
    return filter_by_move_type(pokemon_list, move_type)

def is_valid_starter_service(starter_name):
    return get_pokemon_by_name(starter_name) is not None

def prepare_battle_service(trainer_name, starter_name, previous_rival_name=None):
    starter_pokemon = get_pokemon_by_name(starter_name)

    putative_rivals = []
    for pokemon in get_pokemons():
        if pokemon.name != starter_name and pokemon.name != previous_rival_name:
            putative_rivals.append(pokemon)

    rival_pokemon = random.choice(putative_rivals)

    starter_max_hp = 0
    for stat in starter_pokemon.stats:
        if stat["name"] == "hp":
            starter_max_hp = stat["value"]

    rival_max_hp = 0
    for stat in rival_pokemon.stats:
        if stat["name"] == "hp":
            rival_max_hp = stat["value"]

    starter_contendant = PokemonContendant(starter_pokemon.id, starter_pokemon.name, starter_pokemon.types, starter_pokemon.stats, random.sample(starter_pokemon.moves, 4), starter_max_hp)
    rival_contendant = PokemonContendant(rival_pokemon.id, rival_pokemon.name, rival_pokemon.types, rival_pokemon.stats, random.sample(rival_pokemon.moves, 4), rival_max_hp)

    starter_participant = Participant(trainer_name, starter_contendant)
    rival_participant = Participant("CPU", rival_contendant)

    return Battle([starter_participant, rival_participant], [])