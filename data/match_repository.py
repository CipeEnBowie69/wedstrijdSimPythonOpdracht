import sqlite3

from data.database import get_connection
from domain.exceptions import InvalidMatchError
from domain.models import Match


class MatchRepository:

    def add(self, home_id: int, away_id: int, matchday: int) -> Match:
        conn = get_connection()
        try:
            cursor = conn.execute(
                "INSERT INTO matches (home_id, away_id, matchday) VALUES (?, ?, ?)",
                (home_id, away_id, matchday),
            )
            conn.commit()
        except sqlite3.IntegrityError as err:
            raise InvalidMatchError("A team cannot play against itself.") from err
        finally:
            conn.close()
        return Match(home_id, away_id, matchday, id=cursor.lastrowid)

    def get_all(self) -> list[Match]:
        conn = get_connection()
        try:
            rows = conn.execute(
                "SELECT home_id, away_id, matchday, home_goals, away_goals, id "
                "FROM matches ORDER BY matchday, id"
            ).fetchall()
        finally:
            conn.close()
        return [Match(*row) for row in rows]

    def get_next_matchday(self) -> int | None:
        conn = get_connection()
        try:
            row = conn.execute(
                "SELECT MIN(matchday) FROM matches WHERE home_goals IS NULL"
            ).fetchone()
        finally:
            conn.close()
        return row[0]

    def get_by_matchday(self, matchday: int) -> list[Match]:
        conn = get_connection()
        try:
            rows = conn.execute(
                "SELECT home_id, away_id, matchday, home_goals, away_goals, id "
                "FROM matches WHERE matchday = ? ORDER BY id",
                (matchday,),
            ).fetchall()
        finally:
            conn.close()
        return [Match(*row) for row in rows]

    def save_result(self, match_id: int, home_goals: int, away_goals: int) -> None:
        conn = get_connection()
        try:
            conn.execute(
                "UPDATE matches SET home_goals = ?, away_goals = ? WHERE id = ?",
                (home_goals, away_goals, match_id),
            )
            conn.commit()
        finally:
            conn.close()