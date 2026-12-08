import csv
import os

from config import PROJECT_DIR
from data.match_repository import MatchRepository
from data.team_repository import TeamRepository

EXPORT_PATH = os.path.join(PROJECT_DIR, "matches.csv")


def export_matches(team_repo: TeamRepository, match_repo: MatchRepository) -> int:
    teams_by_id = {team.id: team for team in team_repo.get_all()}
    rows = []
    for match in match_repo.get_all():
        rows.append([
            match.matchday,
            teams_by_id[match.home_id].name,
            teams_by_id[match.away_id].name,
            match.home_goals,
            match.away_goals,
        ])
    with open(EXPORT_PATH, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["matchday", "home", "away", "home_goals", "away_goals"])
        writer.writerows(rows)
    return len(rows)