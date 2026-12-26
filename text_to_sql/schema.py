"""Read the schema straight from the database, so table names never drift."""
import sqlite3
from pathlib import Path


def connect_read_only(db_path):
    path = Path(db_path).resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Database not found: {path}")
    return sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)


def _quote(name):
    return '"' + name.replace('"', '""') + '"'


def get_schema(db_path):
    """Return CREATE TABLE/VIEW statements for the prompt."""
    conn = connect_read_only(db_path)
    try:
        rows = conn.execute(
            "SELECT name, sql FROM sqlite_master "
            "WHERE type IN ('table', 'view') AND name NOT LIKE 'sqlite_%' "
            "ORDER BY name"
        ).fetchall()
        return "\n\n".join(sql + ";" for _, sql in rows if sql)
    finally:
        conn.close()


def get_table_names(db_path):
    conn = connect_read_only(db_path)
    try:
        return [r[0] for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type IN ('table', 'view') "
            "AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    finally:
        conn.close()
