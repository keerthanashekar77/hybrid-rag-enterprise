
from src.router.confidence import evaluate_evidence

# Test 1: SQL evidence available
result = evaluate_evidence(
    "sql",
    sql_result={"success": True, "rows": [{"revenue": 5000}]}
)
print("Test 1:", result)

# Test 2: SQL evidence missing
result = evaluate_evidence(
    "sql",
    sql_result=None
)
print("Test 2:", result)

# Test 3: Both sources available
result = evaluate_evidence(
    "hybrid",
    sql_result={"success": True, "rows": [{"sales": 5000}]},
    documents=["Sales report says revenue increased."]
)
print("Test 3:", result)

# Test 4: One hybrid source missing
result = evaluate_evidence(
    "hybrid",
    sql_result={"success": True, "rows": [{"sales": 5000}]},
    documents=[]
)
print("Test 4:", result)
