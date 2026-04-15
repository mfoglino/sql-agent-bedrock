"""Bedrock LLM client for SQL generation and result summarization."""

import json
import boto3

MODEL_ID = "us.anthropic.claude-3-5-haiku-20241022-v1:0"


def get_client(profile: str = "caylent-dev-test", region: str = "us-east-1"):
    session = boto3.Session(profile_name=profile, region_name=region)
    return session.client("bedrock-runtime")


def invoke(client, prompt: str, system: str = "", max_tokens: int = 1024) -> str:
    """Invoke Bedrock Claude and return the text response."""
    messages = [{"role": "user", "content": [{"type": "text", "text": prompt}]}]

    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": max_tokens,
        "messages": messages,
    }
    if system:
        body["system"] = system

    response = client.invoke_model(
        modelId=MODEL_ID,
        contentType="application/json",
        accept="application/json",
        body=json.dumps(body),
    )

    result = json.loads(response["body"].read())
    return result["content"][0]["text"]


def generate_sql(client, schema: str, question: str) -> str:
    """Generate a SQL query from a natural language question."""
    system = (
        "You are a SQL expert. Given a database schema and a question, "
        "generate a single DuckDB-compatible SQL query that answers the question. "
        "Return ONLY the SQL query, no explanation, no markdown formatting, no code fences."
    )

    prompt = f"""Database schema:
{schema}

Question: {question}

SQL query:"""

    return invoke(client, prompt, system=system, max_tokens=512).strip()


def summarize_results(client, question: str, sql: str, results: str) -> str:
    """Summarize query results in natural language."""
    system = (
        "You are a helpful data analyst. Given a question, the SQL query used, "
        "and the results, provide a concise natural language answer. "
        "Be direct and specific with numbers."
    )

    prompt = f"""Question: {question}

SQL query used:
{sql}

Results:
{results}

Answer:"""

    return invoke(client, prompt, system=system, max_tokens=512)
