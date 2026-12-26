
from src.router.query_router import route_question
from src.router.confidence import evaluate_evidence


def run_pipeline(question, sql_result=None, documents=None):

    # Step 1: Route the question
    route = route_question(question)

    # Step 2: Evaluate available evidence
    evidence = evaluate_evidence(
        route,
        sql_result=sql_result,
        documents=documents
    )

    # Step 3: Prepare the result
    result = {
        "question": question,
        "route": route,
        "confidence_score": evidence["confidence_score"],
        "decision": evidence["decision"],
        "missing_sources": evidence["missing_sources"]
    }

    return result
