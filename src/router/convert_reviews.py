
import os
import pandas as pd

INPUT = "structured_data/raw/olist_order_reviews_dataset.csv"
OUTPUT = "documents/real/olist_customer_reviews"

os.makedirs(OUTPUT, exist_ok=True)

df = pd.read_csv(INPUT)

for i, row in df.iterrows():
    title = str(row.get("review_comment_title", ""))
    comment = str(row.get("review_comment_message", ""))
    score = row.get("review_score", "")
    order_id = row.get("order_id", "")

    # Skip records with no meaningful review text
    if title == "nan":
        title = ""
    if comment == "nan":
        comment = ""

    if not title.strip() and not comment.strip():
        continue

    content = f"""
SOURCE: Olist customer review dataset
DATA TYPE: REAL CUSTOMER REVIEW
ORDER ID: {order_id}
REVIEW SCORE: {score}

REVIEW TITLE:
{title}

REVIEW COMMENT:
{comment}
"""

    filename = os.path.join(OUTPUT, f"review_{i}.txt")

    with open(filename, "w", encoding="utf-8") as f:
        f.write(content.strip())

print("Review documents created.")
