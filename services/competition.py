from data.match_repository import MatchRepository
from data.team_repository import TeamRepository
from domain.models import Match
from services.simulator import simulate_match


def simulate_next_matchday(
    team_repo: TeamRepository, match_repo: MatchRepository
) -> tuple[int, list[Match]] | None:
    matchday = match_repo.get_next_matchday()
    if matchday is None:
        return None

    teams_by_id = {team.id: team for team in team_repo.get_all()}
    played = []
    for match in match_repo.get_by_matchday(matchday):
        if match.is_played:
            continue
        home = teams_by_id[match.home_id]
        away = teams_by_id[match.away_id]
        home_goals, away_goals = simulate_match(home, away)
        match_repo.save_result(match.id, home_goals, away_goals)
        match.home_goals = home_goals
        match.away_goals = away_goals
        played.append(match)

    return matchday, played