# System Architecture

## 1. Project Overview

The Enterprise AI Data Analyst & Business Intelligence Copilot converts business questions into safe SQL queries, executes them against a read-only warehouse, and explains the results using tables and charts.

This document describes the planned architecture of the project.

## 2. High-Level Architecture

### A. Business Question to Answer

```text
Business Question
       |
       v
FastAPI
(Login, Roles, Request Handling)
       |
       v
Agent Workflow (LangGraph)
       |
       v
Catalog Search
(Tables, Columns, Joins, Metrics)
       |
       v
SQL Plan and Generation
       |
       v
SQL Safety Check
(Python Validation)
       |
       v
Read-Only Database
(Execution Time and Row Limits)
       |
       v
Result Check
       |
       v
Business Answer and Chart
```

### B. Data Preparation Flow

```text
Raw Data Files
      |
      v
PySpark Jobs
      |
      v
Clean Parquet Tables
      |
      v
PostgreSQL Warehouse
      |
      v
Warehouse Catalog
```

### C. Component Responsibilities

| Component | Responsibility |
|---|---|
| FastAPI | API endpoints, login, roles and request handling |
| Agents | Plan the workflow using LangGraph |
| Catalog | Store table, column, join, metric and access metadata |
| SQL Safety | Validate SQL and enforce safety rules |
| Search | Find relevant tables and business definitions |
| Spark Jobs | Clean raw data and prepare warehouse data |
| PostgreSQL | Store analytical warehouse data |
| MCP Server | Expose approved tools through MCP |
| UI | Provide the question page, charts and steward interface |
| Evaluation | Store questions, expected SQL and evaluation results |

## 3. Important Design Rules

- SQL queries must be validated before execution.
- Database access must be read-only.
- Query execution must have time and row limits.
- Business metrics must follow clearly defined rules.
- Catalog metadata must not contain unsupported guesses.
- Sensitive data must follow access restrictions.
- Spark jobs prepare data; they do not answer live business questions.

## 4. Implementation Status

This document describes the target architecture. Components will be implemented incrementally across the project stages.

| Stage | Main focus |
|---|---|
| Stage 0 | Repository setup and project foundations |
| Stage 1 | Warehouse catalog, SQL safety, business metrics and query result handling |
| Stage 2 | FastAPI and safe query execution |
| Stage 3 | PySpark data preparation |
| Stage 4 | GenAI fundamentals |
| Stage 5 | Retrieval-Augmented Generation (RAG) |
| Stage 6 | Agents and MCP |
| Stage 7 | Fine-tuning and optimisation |