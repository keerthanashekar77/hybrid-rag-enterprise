# hybrid-rag-enterprise
Hybrid RAG for Enterprise Decision Support

Project Overview

Hybrid RAG for Enterprise Decision Support is an AI-powered chatbot designed to help company managers make informed decisions using both structured and unstructured data.

The system combines Text-to-SQL and Retrieval-Augmented Generation (RAG) to answer questions about business data and company documents. A query router determines which information source is needed, while a confidence-based escalation layer helps prevent unsupported answers.

Problem Statement

Enterprise information is often spread across databases and documents. Managers may need to search multiple systems to answer business questions.

This project aims to provide a unified chatbot that retrieves relevant information, generates evidence-based answers, and escalates uncertain responses for human review.

Key Features

- Natural-language question answering
- Text-to-SQL for structured business data
- Document retrieval for reports, policies, and meeting notes
- Query routing to SQL, document retrieval, or both
- Hybrid answers combining multiple information sources
- Source-based responses and citations
- Confidence checking and human escalation for uncertain answers

System Workflow

1. The user asks a question through the chatbot.
2. The query router identifies the required information source.
3. Structured questions are handled by the Text-to-SQL module.
4. Document-based questions are handled by the RAG module.
5. Hybrid questions use both modules.
6. Retrieved evidence is combined into an answer.
7. The confidence layer checks whether the answer is sufficiently supported.
8. The system provides an answer or escalates it for human review.

Technology Stack

- Programming Language: Python
- Database: SQLite / PostgreSQL
- LLM: Ollama with a supported open-source language model
- RAG Framework: LangChain or LlamaIndex
- Vector Database: Chroma or Qdrant
- Frontend: Streamlit
- Evaluation: SQL execution accuracy, retrieval metrics, faithfulness, routing accuracy, and latency

Team Modules

Module| Responsibility
Data and Knowledge Base| Prepare business documents and knowledge base
Text-to-SQL| Convert natural-language questions into safe SQL queries
Query Router and Confidence Layer| Route questions and assess answer reliability
Frontend, Evaluation, and Integration| Build the interface, integrate modules, and evaluate the system

Project Structure

hybrid-rag-enterprise/
├── README.md
├── src/
│   └── router/
│       └── query_router.py
├── data/
├── requirements.txt
└── app.py

The project structure will be updated as modules are developed and integrated.

Expected Outcome

A working enterprise decision-support chatbot that can answer questions using business databases and documents, provide supporting evidence, and request human review when confidence is low.

Project Status

Currently under development as an academic mini project.