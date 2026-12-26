
from src.pipeline.hybrid_pipeline import run_pipeline

# Test 1: SQL question with SQL evidence
result1 = run_pipeline(
    "What is the total revenue?",
    sql_result={
        "success": True,
        "rows": [{"revenue": 5000}]
    }
)

print("\nTEST 1: SQL QUESTION")
print(result1)


# Test 2: Document question with document evidence
result2 = run_pipeline(
    "What is the refund policy?",
    documents=["The refund policy allows returns within 30 days."]
)

print("\nTEST 2: DOCUMENT QUESTION")
print(result2)


# Test 3: Hybrid question with both sources
result3 = run_pipeline(
    "Why did sales decrease according to the report?",
    sql_result={
        "success": True,
        "rows": [{"sales": 1000}]
    },
    documents=["The report mentions a decline in sales."]
)

print("\nTEST 3: HYBRID QUESTION")
print(result3)
