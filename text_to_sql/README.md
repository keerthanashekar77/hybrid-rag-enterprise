# Text-to-SQL module (Member 2)

## Setup
1. Install Ollama, then run `ollama pull qwen2.5:7b` (change with the `OLLAMA_MODEL` variable).
2. Install the test tool: `pip install pytest`.
3. Put the Olist CSVs in `structured_data/raw/`, then from the project root run
   `pip install pandas` and `python src/router/create_database.py`.
   This creates `structured_data/database/olist.db` (override with `COMPANY_DB`).

## Use (Member 3)
    from text_to_sql import execute_business_query
    result = execute_business_query("Which five products generated the highest revenue?")

Returns `{"success", "sql", "columns", "rows", "error"}`. At most 100 rows.
On failure `success` is false, `columns` and `rows` are empty, `error` explains why.

## Test
Run from the project root: `python -m pytest text_to_sql`

Tests use a fake model, so they check safety and execution, not SQL accuracy.
