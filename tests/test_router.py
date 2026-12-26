
from src.router.query_router import route_question

test_cases = [
    ("What is the total revenue?", "sql"),
    ("How many orders were placed?", "sql"),
    ("Which product has the highest sales?", "sql"),
    ("What is the refund policy?", "documents"),
    ("What did the meeting decide?", "documents"),
    ("Why did sales decrease according to the report?", "hybrid"),
]

for question, expected in test_cases:
    actual = route_question(question)

    if actual == expected:
        print("PASS:", question)
    else:
        print("FAIL:", question,
              "| Expected:", expected,
              "| Got:", actual)
