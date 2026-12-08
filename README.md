wedstrijdSimPythonOpdracht

# wedstrijdSimPythonOpdracht

Command line applicatie om voetbalteams en wedstrijden te beheren en wedstrijden te simuleren.
Gemaakt als opdracht voor het vak Programming in Python (VIVES).

De teams en uitslagen dienen als testdata voor een ander eigen project.

## Functionaliteiten

- Teams tonen, toevoegen en hun ratings (aanval, verdediging) aanpassen
- Wedstrijden toevoegen per speeldag, met een voorgestelde speeldag
- Wedstrijden tonen, met uitslag of nog te spelen
- De volgende speeldag simuleren
- Alle wedstrijden exporteren naar een CSV-bestand

### Simulatie

Per team wordt het aantal aanvallen bepaald door `aanval // 10`.
Elke aanval wordt een doelpunt met kans `factor * aanval / (aanval + verdediging tegenstander)`.
De thuisploeg heeft factor 0.33, de uitploeg 0.25 (thuisvoordeel).
De factoren staan bovenaan `services/simulator.py`.

## Installatie

Vereist: Python 3.11 of hoger.

```
git clone https://github.com/CipeEnBowie69/wedstrijdSimPythonOpdracht
cd wedstrijdSimPythonOpdracht
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Op macOS/Linux: `python3 -m venv .venv` en `source .venv/bin/activate`.

## Instellingenbestand

De instellingen staan in een bestand `.env` in de hoofdmap. Dit bestand zit niet in git.
Kopieer het voorbeeld en pas het aan indien nodig:

```
copy .env.example .env
```

Inhoud:

```
DB_PATH=wedstrijdsim.db
```

`DB_PATH` is de locatie van de SQLite-database.
Een relatief pad is relatief ten opzichte van de projectmap, een absoluut pad mag ook.

## Database

Plaats de voorbeelddatabase `wedstrijdsim.db` op de locatie uit `DB_PATH` (standaard: de projectmap).
Bestaat er geen database, dan maakt de applicatie bij het opstarten een lege aan met de nodige tabellen.

Tabellen:

| Tabel | Kolommen |
|---|---|
| `teams` | `id`, `name` (uniek), `attack`, `defense` |
| `matches` | `id`, `home_id`, `away_id`, `matchday`, `home_goals`, `away_goals` |

`home_id` en `away_id` verwijzen naar `teams.id`. Een team kan niet tegen zichzelf spelen.
Zolang een wedstrijd niet gespeeld is, zijn `home_goals` en `away_goals` leeg.

## Gebruik

Vanuit de projectmap, met de virtuele omgeving geactiveerd:

```
python main.py
```

De export komt in `matches.csv` in de projectmap (scheidingsteken `;`).

## Structuur

```
main.py          startpunt
config.py        leest de instellingen uit .env
domain/          dataklassen Team en Match, eigen excepties
data/            databaseconnectie en repositories (alle SQL)
services/        simulator, simulatie van een speeldag, CSV-export
ui/              menu en invoer in de terminal
```