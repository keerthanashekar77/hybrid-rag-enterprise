import sqlite3
from pathlib import Path

from text_to_sql.executor import run_query


def test_reference_queries_pass_safety_and_run(tmp_path):
    """Empty tables with the Olist column names; checks syntax, not answers."""
    path = str(tmp_path / "olist.db")
    conn = sqlite3.connect(path)
    conn.executescript("""
        CREATE TABLE olist_orders_dataset (order_id, customer_id, order_status, order_purchase_timestamp);
        CREATE TABLE olist_order_items_dataset (order_id, product_id, seller_id, price, freight_value);
        CREATE TABLE olist_products_dataset (product_id, product_category_name);
        CREATE TABLE olist_order_reviews_dataset (order_id, review_score);
        CREATE TABLE olist_order_payments_dataset (order_id, payment_type);
    """)
    conn.close()
    text = (Path(__file__).parents[1] / "reference_queries.sql").read_text()
    queries = [q for q in text.split(";") if "SELECT" in q]
    assert len(queries) == 7
    for query in queries:
        result = run_query(query.strip(), path)
        assert result["success"], result["error"]
