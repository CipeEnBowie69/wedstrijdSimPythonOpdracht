import sqlite3

from domain.exceptions import DuplicateTeamError
from data.database import get_connection
from domain.models import Team


class TeamRepository:

    def add(self, name: str, attack: int, defense: int) -> Team:
        conn = get_connection()
        try:
            cursor = conn.execute(
                "INSERT INTO teams (name, attack, defense) VALUES (?, ?, ?)",
                (name, attack, defense),
            )
            conn.commit()
        except sqlite3.IntegrityError as err:
            raise DuplicateTeamError(f"A team named '{name}' already exists.") from err
        finally:
            conn.close()
        return Team(name, attack, defense, cursor.lastrowid)

    def get_all(self) -> list[Team]:
        conn = get_connection()
        try:
            rows = conn.execute(
                "SELECT name, attack, defense, id FROM teams ORDER BY name"
            ).fetchall()
        finally:
            conn.close()
        return [Team(*row) for row in rows]

    def update_ratings(self, team_id: int, attack: int, defense: int) -> bool:
        conn = get_connection()
        try:
            cursor = conn.execute(
                "UPDATE teams SET attack = ?, defense = ? WHERE id = ?",
                (attack, defense, team_id),
            )
            conn.commit()
        finally:
            conn.close()
        return cursor.rowcount == 1

