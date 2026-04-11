from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
import sqlite3
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from config import DB_PATH
import re

load_dotenv()


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

SCHEMA = """
Tables:

orders(
    order_id INTEGER,
    customer_name TEXT,
    product TEXT,
    price INTEGER,
    status TEXT,        -- values: delivered, pending, shipped, delievered, cancelled
    date TEXT           -- format: YYYY-MM-DD , status updated date
)
customers(
    customer_id INTEGER,
    name TEXT,
    tier TEXT           -- values: silver, gold, platinum
)
RELATIONSHIPS:
    orders.customer_name → customers.name
"""


sql_prompt = PromptTemplate(
    template="""You are an expert SQLite assistant.
Convert the user question into a SAFE SQL query.

Rules:
- ONLY use SELECT queries
- NEVER use DELETE, UPDATE, INSERT, DROP, ALTER
- Use ONLY the tables in schema
- Always add LIMIT 10
- Return ONLY raw SQL, no backticks, no explanation

{schema}

User Question: {user_input}

SQL:""",
    input_variables=["schema", "user_input"],
)

FORBIDDEN = ["DELETE", "UPDATE", "INSERT", "DROP", "ALTER"]


def run_sql(query: str) -> str:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute(query)
        rows = cursor.fetchall()
        if not rows:
            return "No results found."

        columns = [desc[0] for desc in cursor.description]

        # ✅ Proper markdown table format
        header = "| " + " | ".join(columns) + " |"
        separator = "| " + " | ".join(["---"] * len(columns)) + " |"
        data_rows = []
        for row in rows:
            data_rows.append("| " + " | ".join(str(v) for v in row) + " |")

        return "\n".join([header, separator] + data_rows)

    except Exception as e:
        print(f"❌ SQL ERROR       : {str(e)}")
        print(f"❌ QUERY THAT FAILED: {query}")
        return f"SQL Error: {str(e)}"
    finally:
        conn.close()


@tool
def sql_tool(user_input: str) -> str:
    """Use this tool for order status, delivery tracking,
    sales data, customer info and orders from the database."""

    # Generate SQL
    query = (
        (sql_prompt | llm)
        .invoke({"schema": SCHEMA, "user_input": user_input})
        .content.strip()
    )

    # Clean backticks
    query = re.sub(r"```(?:sql)?", "", query).strip()
    # print(f"\n🔍 Generated SQL: {query}")

    # Safety check
    if any(word in query.upper() for word in FORBIDDEN):
        return "Unsafe query detected. Aborting."

    result = run_sql(query)
    return f"SQL Query:\n{query}\n\nResult:\n{result}"
