from dataclasses import dataclass


@dataclass
class Team:
    naam: str
    aanval: int
    verdediging: int
    id: int | None = None


@dataclass
class Match:
    thuis_id: int
    uit_id: int
    speeldag: int
    thuis_goals: int | None = None
    uit_goals: int | None = None
    id: int | None = None

    @property
    def gespeeld(self) -> bool:
        return self.thuis_goals is not None