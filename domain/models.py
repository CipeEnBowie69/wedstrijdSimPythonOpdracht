from dataclasses import dataclass


@dataclass
class Team:
    name: str
    attack: int
    defense: int
    id: int | None = None


@dataclass
class Match:
    home_id: int
    away_id: int
    matchday: int
    home_goals: int | None = None
    away_goals: int | None = None
    id: int | None = None

    @property
    def is_played(self) -> bool:
        return self.home_goals is not None