"""Turn an English question into SQL with a local Ollama model."""
import json
import os
import re
import urllib.request

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
CANNOT_ANSWER = "CANNOT_ANSWER"

PROMPT = """You write SQLite queries.

Database schema:
{schema}

Notes on this data (Olist e-commerce), where these tables exist:
- Item sales value is SUM(price) from olist_order_items_dataset; freight_value is shipping.
- Delivered orders have order_status = 'delivered'.
- Dates are text; use strftime('%Y-%m', order_purchase_timestamp) for months.
- customer_unique_id identifies a person; customer_id is new for every order.

Rules:
- Return exactly one SELECT statement and nothing else.
- Use only the tables and columns in the schema.
- If the schema cannot answer the question, or the question is too vague
  (for example "best" without a measure), return {cannot}.

Question: {question}
SQL:"""


def ollama_generate(prompt):
    body = json.dumps({
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0},
    }).encode()
    request = urllib.request.Request(
        OLLAMA_URL + "/api/generate", data=body,
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)["response"]


def extract_sql(text):
    """Strip code fences and chatter that models often add."""
    fenced = re.search(r"```(?:sql|sqlite)?\s*(.*?)```", text, re.S | re.I)
    if fenced:
        text = fenced.group(1)
    start = re.search(r"^\s*(SELECT|WITH|INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|PRAGMA|ATTACH)\b",
                      text, re.I | re.M)
    if start:
        text = text[start.start():]
    return text.strip()


def generate_sql(question, schema, llm=None):
    prompt = PROMPT.format(schema=schema, question=question, cannot=CANNOT_ANSWER)
    reply = (llm or ollama_generate)(prompt)
    if CANNOT_ANSWER in reply:
        return CANNOT_ANSWER
    return extract_sql(reply)
