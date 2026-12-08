import random

from domain.models import Team

HOME_FACTOR = 0.33
AWAY_FACTOR = 0.25


def simulate_goals(attacker: Team, defender: Team, factor: float) -> int:
    attacks = attacker.attack // 10
    chance = factor * attacker.attack / (attacker.attack + defender.defense)
    goals = 0
    for _ in range(attacks):
        if random.random() < chance:
            goals += 1
    return goals


def simulate_match(home: Team, away: Team) -> tuple[int, int]:
    home_goals = simulate_goals(home, away, HOME_FACTOR)
    away_goals = simulate_goals(away, home, AWAY_FACTOR)
    return home_goals, away_goals