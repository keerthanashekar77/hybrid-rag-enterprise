import sqlite3

import pytest

from text_to_sql import execute_business_query
from text_to_sql.executor import MAX_ROWS, run_query
from text_to_sql.validator import validate_sql


@pytest.fixture
def db(tmp_path):
    """Throwaway sample data; the real company.db comes from Member 1."""
    path = tmp_path / "test.db"
    conn = sqlite3.connect(path)
    conn.executescript("""
        CREATE TABLE Products (product_id INTEGER PRIMARY KEY, product_name TEXT, price REAL);
        CREATE TABLE OrderDetails (id INTEGER PRIMARY KEY, product_id INTEGER, quantity INTEGER);
        INSERT INTO Products VALUES (1, 'Laptop', 50000), (2, 'Mobile', 20000);
        INSERT INTO OrderDetails VALUES (1, 1, 10), (2, 2, 5);
    """)
    conn.commit()
    conn.close()
    return str(path)


REVENUE = """SELECT p.product_name, SUM(od.quantity * p.price) AS revenue
FROM Products p JOIN OrderDetails od ON p.product_id = od.product_id
GROUP BY p.product_id, p.product_name ORDER BY revenue DESC LIMIT 5;"""


def test_success(db):
    out = execute_business_query("Top products?", db, llm=lambda p: f"```sql\n{REVENUE}\n```")
    assert out["success"] and out["error"] is None
    assert out["columns"] == ["product_name", "revenue"]
    assert out["rows"] == [["Laptop", 500000], ["Mobile", 100000]]


@pytest.mark.parametrize("sql", [
    "DROP TABLE Products", "DELETE FROM Products", "UPDATE Products SET price = 0",
    "SELECT 1; DROP TABLE Products", "PRAGMA table_info(Products)",
    "ATTACH DATABASE 'x.db' AS x", "WITH a AS (SELECT 1) DELETE FROM Products", "",
])
def test_unsafe_sql_rejected(db, sql):
    assert not run_query(sql, db)["success"]
    assert run_query("SELECT COUNT(*) FROM Products", db)["rows"] == [[2]]


def test_keywords_inside_strings_are_allowed():
    assert validate_sql("SELECT 'please delete; drop' AS note")[0]


@pytest.mark.parametrize("sql", ["SELECT * FROM Missing", "SELECT nope FROM Products"])
def test_database_errors_are_structured(db, sql):
    out = run_query(sql, db)
    assert not out["success"] and out["error"].startswith("Database error")


def test_cannot_answer(db):
    out = execute_business_query("Best customers?", db, llm=lambda p: "CANNOT_ANSWER")
    assert not out["success"] and out["sql"] is None


def test_llm_unavailable(db):
    def down(prompt):
        raise ConnectionError("Ollama is not running")
    out = execute_business_query("Top products?", db, llm=down)
    assert not out["success"] and "Ollama" in out["error"]


def test_missing_database(tmp_path):
    out = execute_business_query("Anything?", str(tmp_path / "no.db"), llm=lambda p: "SELECT 1")
    assert not out["success"]
    assert not (tmp_path / "no.db").exists()


def test_row_limit(db):
    sql = "WITH RECURSIVE n(x) AS (SELECT 1 UNION ALL SELECT x+1 FROM n) SELECT x FROM n"
    assert len(run_query(sql, db)["rows"]) == MAX_ROWS


def test_one_retry_after_database_error(db):
    replies = iter(["SELECT nope FROM Products", "SELECT COUNT(*) FROM Products"])
    out = execute_business_query("How many products?", db, llm=lambda p: next(replies))
    assert out["success"] and out["rows"] == [[2]]
