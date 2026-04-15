"""SQL Agent — interactive CLI for natural language to SQL queries."""

import duckdb
from db import create_sample_data, get_schema, execute_query
from llm import get_client, generate_sql, summarize_results


def main():
    print("🔧 Setting up database...")
    conn = duckdb.connect()
    create_sample_data(conn)
    schema = get_schema(conn)

    print("🔌 Connecting to Bedrock...")
    client = get_client()

    print(f"\n📊 Available tables:\n{schema}\n")
    print("Ask questions in plain English. Type 'quit' to exit.\n")

    while True:
        question = input("❓ Your question: ").strip()
        if not question or question.lower() in ("quit", "exit", "q"):
            print("Bye!")
            break

        try:
            # Step 1: Generate SQL
            sql = generate_sql(client, schema, question)
            print(f"\n📝 Generated SQL:\n{sql}\n")

            # Step 2: Execute query
            results = execute_query(conn, sql)
            print(f"📋 Results:\n{results}\n")

            # Step 3: Summarize
            answer = summarize_results(client, question, sql, results)
            print(f"💬 Answer:\n{answer}\n")
            print("-" * 60)

        except Exception as e:
            print(f"\n❌ Error: {e}\n")
            print("-" * 60)


if __name__ == "__main__":
    main()
