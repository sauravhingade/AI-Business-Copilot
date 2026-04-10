import sqlite3

conn = sqlite3.connect("data/db/database.db")
cursor = conn.cursor()

# List all tables
print("=== TABLES IN DATABASE ===")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
for table in tables:
    print(f"  - {table[0]}")

# Show structure of each table
print("\n=== TABLE STRUCTURES ===")
for table in tables:
    table_name = table[0]
    print(f"\n[{table_name}]")
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = cursor.fetchall()
    for col in columns:
        print(
            f"  col_id={col[0]}  name={col[1]}  type={col[2]}  not_null={col[3]}  default={col[4]}  pk={col[5]}"
        )

# Preview all data
print("\n=== TABLE DATA ===")
for table in tables:
    table_name = table[0]
    print(f"\n[{table_name}]")
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    if rows:
        for row in rows:
            print(f"  {row}")
    else:
        print("  (empty)")

conn.close()
