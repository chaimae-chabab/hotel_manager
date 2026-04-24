from dotenv import load_dotenv
import sqlalchemy as sql
import os

load_dotenv()

DIALECT = "mysql+mysqlconnector"
HOST = os.getenv("MYSQL_HOST")
DB = os.getenv("MYSQL_DATABASE")

USER = os.getenv("MYSQL_USER")
PASS = os.getenv("MYSQL_PASSWORD")


def get_engine():
    return sql.create_engine(f"{DIALECT}://{USER}:{PASS}@{HOST}/{DB}", echo=True)
