from sqlalchemy import text
from engine import get_engine
import os

SQL_FILES = ["tables.sql", "fill.sql"]


def setup_db():
    """Executes multiple SQL files in order to seed the database."""
    engine = get_engine()

    try:
        with engine.begin() as conn:
            for sql_file in SQL_FILES:
                print(f"Executing {sql_file}...")

                with open(sql_path(sql_file), "r") as f:
                    sql = f.read()

                statements = [s.strip() for s in sql.split(";") if s.strip()]
                for stmt in statements:
                    conn.execute(text(stmt))

        print("Setup complete!")

    except Exception as e:
        print(f"Setup failed: {e}")


def sql_path(*parts: str) -> str:
    return os.path.join(os.path.dirname(__file__), "sql", *parts)


if __name__ == "__main__":
    setup_db()
