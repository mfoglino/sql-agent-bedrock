# SQL Agent — Amazon Bedrock + DuckDB

A natural language to SQL agent that translates plain English questions into SQL queries, executes them against DuckDB, and returns human-readable answers.

## Architecture

```
User Question (natural language)
        │
        ▼
  Bedrock Claude (NL → SQL)
        │
        ▼
  DuckDB (execute query)
        │
        ▼
  Bedrock Claude (summarize results)
        │
        ▼
  Answer (natural language)
```

## Setup

### Infrastructure

```bash
cd terraform
terraform init
terraform apply
```

### Application

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Usage

```bash
export AWS_PROFILE=caylent-dev-test
python src/agent.py
```

## Project Structure

```
├── terraform/     # AWS infrastructure (Bedrock model access)
├── src/           # Application code
├── data/          # Sample datasets
├── tests/         # Tests
└── requirements.txt
```
