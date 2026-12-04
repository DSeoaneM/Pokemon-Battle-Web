from flask import Blueprint, redirect, render_template, request, session, url_for
from app.decorators.decorators import logged_user
from app.models.exceptions import InvalidMoveException, BattleOverException
from app.services.pokemon_service import prepare_battle_service, get_pokemon_by_id_service

battle_bp = Blueprint("battle", __name__)

@battle_bp.route("", methods=["GET", "POST"])
@logged_user
def battle():
    if not session.get("starter_name"):
        session["battle_error"] = ["Introduce your starter Pokémon name to access Pokémon Battle Web"]
        return redirect(url_for("pokemons.pokemon_list"))

    if session.get("battle") is None:
        session["battle"] = prepare_battle_service(session["trainer_name"], session["starter_name"])

    current_battle = session["battle"]

    if request.method == "POST":
        if request.form.get("action") == "new":
            previous_rival_name = current_battle.participants[1].pokemon.name
            session["battle"] = prepare_battle_service(session["trainer_name"], session["starter_name"], previous_rival_name)
        else:
            move_name = request.form.get("move", "")
            try:
                current_battle.attack(move_name)
                session["battle"] = current_battle
            except InvalidMoveException as error:
                session["attack_error"] = str(error)
            except BattleOverException as error:
                session["attack_error"] = str(error)
        return redirect(url_for("battle.battle"))

    starter_sprite = get_pokemon_by_id_service(current_battle.participants[0].pokemon.id).sprites["back_default"]
    rival_sprite = get_pokemon_by_id_service(current_battle.participants[1].pokemon.id).sprites["front_default"]
    error = session.pop("attack_error", None)

    return render_template("battle.html", battle=current_battle, starter_sprite=starter_sprite, rival_sprite=rival_sprite, error=error)
