from domain.exceptions import DuplicateTeamError, InvalidMatchError
from data.team_repository import TeamRepository
from data.match_repository import MatchRepository
from services.competition import simulate_next_matchday
from services.report import EXPORT_PATH, export_matches


def ask_int(prompt: str, minimum: int, maximum: int, default: int | None = None) -> int:
    while True:
        text = input(prompt)
        if text == "" and default is not None:
            return default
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


def ask_team_id(prompt: str, teams_by_id: dict) -> int:
    while True:
        team_id = ask_int(prompt, 1, max(teams_by_id))
        if team_id in teams_by_id:
            return team_id
        print("No team with that id.")
        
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
    team_id = ask_team_id("Team id: ", teams_by_id)
    team = teams_by_id[team_id]
    print(f"Current: attack {team.attack}, defense {team.defense}")
    attack = ask_int("New attack (1-100): ", 1, 100)
    defense = ask_int("New defense (1-100): ", 1, 100)
    repo.update_ratings(team_id, attack, defense)
    print(f"Updated {team.name}.")
    

def print_matches(matches: list, teams_by_id: dict) -> None:
    for match in matches:
        home = teams_by_id[match.home_id].name
        away = teams_by_id[match.away_id].name
        if match.is_played:
            score = f"{match.home_goals} - {match.away_goals}"
        else:
            score = "vs"
        print(f"MD {match.matchday:>2}  {home:>20}  {score:^7}  {away}")


def list_matches(team_repo: TeamRepository, match_repo: MatchRepository) -> None:
    matches = match_repo.get_all()
    if not matches:
        print("No matches yet.")
        return
    teams_by_id = {team.id: team for team in team_repo.get_all()}
    print_matches(matches, teams_by_id)


def add_match(team_repo: TeamRepository, match_repo: MatchRepository) -> None:
    teams = team_repo.get_all()
    if len(teams) < 2:
        print("You need at least two teams.")
        return
    print_teams(teams)
    teams_by_id = {team.id: team for team in teams}
    home_id = ask_team_id("Home team id: ", teams_by_id)
    away_id = ask_team_id("Away team id: ", teams_by_id)
    suggested = max((match.matchday for match in match_repo.get_all()), default=1)
    matchday = ask_int(f"Matchday [{suggested}]: ", 1, 999, default=suggested)
    try:
        match_repo.add(home_id, away_id, matchday)
    except InvalidMatchError as err:
        print(err)
        return
    print(f"Added {teams_by_id[home_id].name} vs {teams_by_id[away_id].name} on matchday {matchday}.")


def simulate_matchday(team_repo: TeamRepository, match_repo: MatchRepository) -> None:
    result = simulate_next_matchday(team_repo, match_repo)
    if result is None:
        print("No unplayed matches.")
        return
    matchday, played = result
    teams_by_id = {team.id: team for team in team_repo.get_all()}
    print(f"Results of matchday {matchday}:")
    print_matches(played, teams_by_id)
    
def export_matches_csv(team_repo: TeamRepository, match_repo: MatchRepository) -> None:
    try:
        count = export_matches(team_repo, match_repo)
    except PermissionError:
        print(f"Cannot write {EXPORT_PATH}. Is it open in Excel? Close it and try again.")
        return
    print(f"Exported {count} matches to {EXPORT_PATH}.")
    
    
def run() -> None:
    team_repo = TeamRepository()
    match_repo = MatchRepository()
    while True:
        print()
        print("1. List teams")
        print("2. Add team")
        print("3. Update team ratings")
        print("4. List matches")
        print("5. Add match")
        print("6. Simulate next matchday")
        print("7. Export matches to CSV")
        print("0. Quit")
        choice = ask_int("Choice: ", 0, 7)
        if choice == 1:
            show_teams(team_repo)
        elif choice == 2:
            add_team(team_repo)
        elif choice == 3:
            update_team_ratings(team_repo)
        elif choice == 4:
            list_matches(team_repo, match_repo)
        elif choice == 5:
            add_match(team_repo, match_repo)
        elif choice == 6:
            simulate_matchday(team_repo, match_repo)
        elif choice == 7:
            export_matches_csv(team_repo, match_repo)
        else:
            print("Goodbye.")
            break