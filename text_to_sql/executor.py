"""Run validated queries and return the structure agreed with Member 3."""
import os
import sqlite3
import time
from pathlib import Path

from .schema import connect_read_only, get_schema
from .text_to_sql import CANNOT_ANSWER, generate_sql
from .validator import validate_sql

DEFAULT_DB = os.getenv(
    "COMPANY_DB", str(Path(__file__).resolve().parents[1] / "structured_data" / "database" / "olist.db"))
MAX_ROWS = 100
TIMEOUT_SECONDS = 30

_ALLOWED = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ,
            sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}


def _authorize(action, arg1, arg2, db_name, source):
    return sqlite3.SQLITE_OK if action in _ALLOWED else sqlite3.SQLITE_DENY


def _result(success, sql=None, columns=None, rows=None, error=None):
    return {"success": success, "sql": sql, "columns": columns or [],
            "rows": rows or [], "error": error}


def run_query(sql, db_path=None):
    valid, error = validate_sql(sql)
    if not valid:
        return _result(False, sql, error=error)
    conn = None
    try:
        conn = connect_read_only(db_path or DEFAULT_DB)
        conn.set_authorizer(_authorize)
        deadline = time.monotonic() + TIMEOUT_SECONDS
        conn.set_progress_handler(lambda: time.monotonic() > deadline, 10000)
        cursor = conn.execute(sql)
        columns = [c[0] for c in cursor.description]
        rows = [list(r) for r in cursor.fetchmany(MAX_ROWS)]
        return _result(True, sql, columns, rows)
    except (sqlite3.Error, sqlite3.Warning, OSError) as exc:
        return _result(False, sql, error=f"Database error: {exc}")
    finally:
        if conn:
            conn.close()


def execute_business_query(question, db_path=None, llm=None):
    """Public interface. Never raises; failures are reported in 'error'."""
    if not question or not question.strip():
        return _result(False, error="Empty question.")
    db_path = db_path or DEFAULT_DB
    try:
        schema = get_schema(db_path)
        sql = generate_sql(question, schema, llm)
    except Exception as exc:  # Ollama down, bad reply, missing database
        return _result(False, error=f"SQL generation failed: {exc}")
    if sql == CANNOT_ANSWER:
        return _result(False, error="The question is unclear or the database cannot answer it.")
    result = run_query(sql, db_path)
    # One retry, only for SQL the database could not run (never for unsafe SQL)
    if not result["success"] and result["error"].startswith("Database error"):
        try:
            fixed = generate_sql(question, schema, llm, failed=(sql, result["error"]))
        except Exception:
            return result
        if fixed != CANNOT_ANSWER:
            result = run_query(fixed, db_path)
    return result
