
def evaluate_evidence(route, sql_result=None, documents=None):
    """
    Check whether all required evidence is available.
    Escalate if any required source is missing or invalid.
    """

    checks = {}

    if route in ["sql", "hybrid"]:
        sql_valid = (
            sql_result is not None
            and sql_result.get("success", False)
            and bool(sql_result.get("rows"))
        )
        checks["sql"] = sql_valid

    if route in ["documents", "hybrid"]:
        docs_valid = documents is not None and len(documents) > 0
        checks["documents"] = docs_valid

    if not checks:
        return {
            "confidence_score": 0.0,
            "decision": "escalate",
            "missing_sources": ["unknown route"]
        }

    score = sum(checks.values()) / len(checks)
    missing = [source for source, valid in checks.items() if not valid]

    if not missing:
        decision = "answer"
    else:
        decision = "escalate"

    return {
        "confidence_score": round(score, 2),
        "decision": decision,
        "missing_sources": missing
    }
