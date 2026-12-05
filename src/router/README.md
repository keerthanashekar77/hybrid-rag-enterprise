
# Hybrid RAG for Enterprise Decision Support
## Shared Project Dataset

This folder contains datasets for our Hybrid RAG mini project.

### 1. Structured data
Location: structured_data/

Main source: Olist Brazilian E-Commerce Public Dataset.

Files include customers, orders, products, sellers, payments,
order items, and customer reviews.

Database:
structured_data/database/olist.db

Database format: SQLite.

### 2. Real documents
Location: documents/real/

Contains real customer reviews from Olist, public SEC annual
reports, and optional Enron emails.

Each source represents a different organization.
Do not treat them as documents belonging to one company.

### 3. Synthetic documents
Location: documents/synthetic/

Contains fictional policies created for academic testing:
- Discount policy
- Return policy
- Employee policy
- Company guidelines
- Inventory policy
- Customer service policy

These are not actual company policies.

### 4. Evaluation questions
Location: evaluation/

Contains sample questions for:
- Text-to-SQL
- Document retrieval
- Hybrid SQL + document retrieval

### 5. Team usage
Member 1: Document loading, chunking, embeddings, retrieval.
Member 2: SQLite database and Text-to-SQL.
Member 3: Routing, answer generation, confidence, escalation.
Member 4: UI, integration, and evaluation.

### Important limitations
- Olist does not provide live inventory stock levels.
- Historical orders do not establish current product availability.
- Olist customer reviews are not official company policies.
- SEC and Enron documents are separate real-world sources.
- Synthetic policies must be identified as synthetic in answers
  and citations.
