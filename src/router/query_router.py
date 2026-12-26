
def route_question(question):
    """
    Decide which data source is needed to answer a question.
    Returns: sql, documents, or hybrid.
    """

    q = question.lower()

    sql_keywords = [
        "sales", "revenue", "total", "average",
        "highest", "lowest", "count", "quantity",
        "customers", "products", "orders",
        "monthly", "profit", "price"
    ]

    document_keywords = [
        "policy", "report", "meeting",
        "recommendation", "guidelines",
        "strategy", "explain", "reason",
        "review", "feedback", "according to"
    ]

    has_sql = any(word in q for word in sql_keywords)
    has_documents = any(word in q for word in document_keywords)

    if has_sql and has_documents:
        return "hybrid"
    elif has_sql:
        return "sql"
    elif has_documents:
        return "documents"
    else:
        return "hybrid"
