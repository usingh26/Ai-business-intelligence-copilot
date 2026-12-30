# Enterprise AI Data Analyst & Business Intelligence Copilot

An AI-powered business intelligence assistant that allows users to ask business questions in natural language and receive data-driven answers using verified metrics and SQL queries.

## Project Overview

The goal of this project is to build a system that can:

- Understand business questions written in natural language.
- Search a data catalog to identify relevant tables and metrics.
- Generate SQL queries based on the available business data.
- Validate queries before execution.
- Execute queries with read-only database access.
- Present results with clear explanations and visualizations.

The system will use FastAPI, LangGraph, PostgreSQL, PySpark, and other supporting technologies.

## Project Structure

```text
copilot_project/
├── agents/
├── app/
├── catalog/
├── data/
├── docs/
├── eval/
├── mcp_server/
├── search/
├── spark_jobs/
├── sqlsafe/
├── tests/
├── ui/
├── .gitignore
├── README.md
└── requirements.txt
```

## Prerequisites

- Python 3.12+
- Git
- pip
- Virtual environment support

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/usingh26/Ai-business-intelligence-copilot.git
cd Ai-business-intelligence-copilot
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running Tests

Run the test suite from the project root:

```bash
python -m pytest -v
```

## Current Implementation

The initial implementation includes:

- A basic SQL check function in `sqlsafe/sql_check.py`.
- Unit tests in `tests/test_sql_check.py`.

The current SQL check only checks whether a query starts with `SELECT`. It is an initial learning exercise, not a complete SQL security validator.

## Development Workflow

1. Create a separate branch for each task.
2. Make small, focused changes.
3. Write or update tests.
4. Run tests before committing.
5. Use meaningful commit messages.
6. Submit changes through pull requests.

## Project Roadmap

- [x] Initial project structure.
- [x] Basic SQL check function and unit tests.
- [x] Complete Stage 0 documentation.
- [x] Configure GitHub Actions CI.
- [ ] Design warehouse tables and relationships.
- [ ] Build the data catalog.
- [ ] Implement the AI agent workflow.
- [ ] Add SQL safety and execution controls.
- [ ] Build the user interface.

## Security

- Never commit `.env` files or credentials.
- Use read-only database access for analytical queries.
- Validate SQL before execution.
- Enforce permissions and query limits in application code.

## Testing

All tests should pass before changes are committed or merged into the main branch.