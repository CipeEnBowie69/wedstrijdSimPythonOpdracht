from data.database import create_tables
from ui.cli import run


def main() -> None:
    create_tables()
    run()


if __name__ == "__main__":
    main()