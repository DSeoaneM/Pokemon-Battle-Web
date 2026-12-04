# POKÉMON BATTLE WEB


## Short description:

Simulation of Pokémon battles with Python and Flask

## Used technologies:

- Python 3.14.7
- Flask 3.1.3
- Jinja2 3.1.6
- Flask-Session 0.8.0

## Functionalities

- Login in the Pokémon Battle Page
- Show the list of selectable Pokémon
- Filter Pokémon by name, types, stats values and/or move type
- Access to detailed information about each Pokémon
- Choose a starter Pokémon to battle
- Pokémon battle 1 vs CPU
- New battle against a different random rival when a battle ends

## Web page access

To enjoy all functionalities of POKÉMON BATTLE WEB, a valid trainer name is required. Only home and login pages are available without registration.

## Session data

Sessions are stored server-side with Flask-Session.

- Trainer name is preserved througout POKÉMON BATTLE WEB pages once user is registered. Without it, only home and login are accessible.
- Options selected in all filters are kept even if Pokémon list page is refreshed. They appear in the URL and were lost when page is changed.
- The whole battle (participants, turns and winner) is stored in the session.
- Choosing a new starter Pokémon in the list discards the previous battle.

# Blueprints

Routes were organised in 3 different blueprints according to the entities they used:

- pokemons_bp: includes routes for listing all Pokémon and Pokémon details.
- battle_bp: includes the route to play a Pokémon battle.
- trainer_bp: includes routes that user can access freely or related to login and logout.

## Project structure:
```
Pokemon-Battle-Web/
├─ requirements: file with project requirements to rebuild it. List of project libraries and modules with their versions.
├─ README: fthis file containing all project information and updates.
├─ .gitignore: file with rules to determine which file are not uploaded to the repository.
├─ venv/: folder containing the libraries and modules required for the project correct working. Not included in this repository; use the requirements file to recreate it.
├─ data/: folder contianing Pokémon data used in this project in JSON format.
└─ app/ 
    ├─ main.py: file with the Python code to run the project.
    ├─ decorators/: decorators with different functionalities.
    ├─ forms/: Flask WTF forms.
    ├─ models/: models for the objects used.
    ├─ repositories/: functionalities to handle data.
    ├─ routes/: routes for the endpoints.
    ├─ services/: services implemented.
    ├─ static/:
        ├─ css: project CSS style sheets.
        ├─ img: folder with images used in this project.
        ├─ js: project JavaScript functionality files.
        └─ video: introductory video.
    └─ templates/: project html templates.
```

## Web routes and views

- /: landing page showing a video with available Pokémon used in this webpage.
- /login: register form to access Pokémon list, details and battle screens.
- /pokemons/: list of Pokémon available in this webpage. Filters by name, types, stats and move types are available. Form to choose the Pokémon to start a battle.
- /pokemons/<id>/: specific features of each Pokémon, including Pokédex number, name, front and back sprites for normal and shiny forms, height, weight, stats and list of moves.
- /battle: shows a Pokémon battle using chosen starter and random CPU rival. Turn's logs describe battle events in natutal language. New battle available afterwards.

## Battle mechanics

- **Hit**: a move always hits if its accuracy is `null`. Otherwise it hits with a probability equal to its accuracy.
- **Damage**: a successful hit deals between 15% and 30% (20% and 40% if move type matches Pokémon type, see below) of the defender's maximum HP, so a battle is never decided in a single hit.
- **Remaining HP**: HP never drops below 0.
- **Turn order**: the trainer always attacks first. The CPU rival answers only if its Pokémon is still standing. The CPU chooses its move at random among its 4 moves.

#### 1. Same-type attack bonus
If the move type matches one of the attacker's types, damage is between **20% and 40%** of the defender's max HP instead of 15%–30%.

#### 2. Stats-based damage
After the percentage is applied, the attacker's offensive power and the defender's defensive power modify the damage folowing the formulae:

`damage = base damage + ((attack + special attack) / 2 − (defense + special defense) / 2) / 5`
