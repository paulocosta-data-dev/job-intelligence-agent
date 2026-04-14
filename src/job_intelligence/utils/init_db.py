import duckdb
import os
from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.getenv("DB_PATH", "/data/job_intelligence.duckdb")

os.makedirs("/data", exist_ok=True)

conn = duckdb.connect(DB_PATH)

with open("sql/ddl/schema.sql") as f:
    conn.execute(f.read())

print("Schema created.")