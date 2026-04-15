"""DuckDB database manager — loads data and executes queries."""

import duckdb
import pandas as pd
import numpy as np


def create_sample_data(conn: duckdb.DuckDBPyConnection) -> None:
    """Create sample tables for demonstration."""
    np.random.seed(42)

    # Sales data
    dates = pd.date_range("2024-01-01", periods=365, freq="D")
    regions = ["North", "South", "East", "West"]
    products = ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard"]

    sales = pd.DataFrame({
        "date": np.random.choice(dates, 2000),
        "region": np.random.choice(regions, 2000),
        "product": np.random.choice(products, 2000),
        "quantity": np.random.randint(1, 20, 2000),
        "unit_price": np.random.choice([29.99, 99.99, 299.99, 499.99, 1299.99], 2000),
    })
    sales["revenue"] = sales["quantity"] * sales["unit_price"]

    conn.execute("CREATE OR REPLACE TABLE sales AS SELECT * FROM sales")

    # Employees data
    departments = ["Engineering", "Sales", "Marketing", "Support", "Finance"]
    employees = pd.DataFrame({
        "id": range(1, 51),
        "name": [f"Employee_{i}" for i in range(1, 51)],
        "department": np.random.choice(departments, 50),
        "salary": np.random.randint(50000, 150000, 50),
        "hire_date": np.random.choice(pd.date_range("2020-01-01", "2024-06-01", freq="ME"), 50),
    })

    conn.execute("CREATE OR REPLACE TABLE employees AS SELECT * FROM employees")


def get_schema(conn: duckdb.DuckDBPyConnection) -> str:
    """Return a string describing all tables and their columns."""
    tables = conn.execute("SHOW TABLES").fetchall()
    schema_parts = []

    for (table_name,) in tables:
        columns = conn.execute(f"DESCRIBE {table_name}").fetchall()
        col_descriptions = [f"  - {col[0]} ({col[1]})" for col in columns]
        schema_parts.append(f"Table: {table_name}\n" + "\n".join(col_descriptions))

    return "\n\n".join(schema_parts)


def execute_query(conn: duckdb.DuckDBPyConnection, query: str) -> str:
    """Execute a SQL query and return results as a formatted string."""
    result = conn.execute(query)
    df = result.fetchdf()
    if df.empty:
        return "Query returned no results."
    return df.to_string(index=False)
