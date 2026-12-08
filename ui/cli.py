from domain.exceptions import DuplicateTeamError
from data.team_repository import TeamRepository


def ask_int(prompt: str, minimum: int, maximum: int) -> int:
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Please enter a number between {minimum} and {maximum}.")


def ask_text(prompt: str) -> str:
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")
        
        
def print_teams(teams: list) -> None:
    for team in teams:
        print(f"{team.id:>3}. {team.name:<20} attack {team.attack:>3}  defense {team.defense:>3}")


def show_teams(repo: TeamRepository) -> None:
    teams = repo.get_all()
    if not teams:
        print("No teams yet.")
        return
    print_teams(teams)


def add_team(repo: TeamRepository) -> None:
    name = ask_text("Team name: ")
    attack = ask_int("Attack (1-100): ", 1, 100)
    defense = ask_int("Defense (1-100): ", 1, 100)
    try:
        team = repo.add(name, attack, defense)
    except DuplicateTeamError as err:
        print(err)
        return
        print(f"A team named '{name}' already exists.")
        return
    print(f"Added {team.name} with id {team.id}.")


def update_team_ratings(repo: TeamRepository) -> None:
    teams = repo.get_all()
    if not teams:
        print("No teams yet.")
        return
    print_teams(teams)
    teams_by_id = {team.id: team for team in teams}
    while True:
        team_id = ask_int("Team id: ", 1, max(teams_by_id))
        if team_id in teams_by_id:
            break
        print("No team with that id.")
    team = teams_by_id[team_id]
    print(f"Current: attack {team.attack}, defense {team.defense}")
    attack = ask_int("New attack (1-100): ", 1, 100)
    defense = ask_int("New defense (1-100): ", 1, 100)
    repo.update_ratings(team_id, attack, defense)
    print(f"Updated {team.name}.")
    
def run() -> None:
    repo = TeamRepository()
    while True:
        print()
        print("1. List teams")
        print("2. Add team")
        print("3. Update team ratings")
        print("0. Quit")
        choice = ask_int("Choice: ", 0, 3)
        if choice == 1:
            show_teams(repo)
        elif choice == 2:
            add_team(repo)
        elif choice == 3:
            update_team_ratings(repo)
        else:
            print("Goodbye.")
            break