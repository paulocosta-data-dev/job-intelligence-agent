import duckdb
import os
from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.getenv("DB_PATH", "/data/job_intelligence.duckdb")

conn = duckdb.connect(DB_PATH)

candidate_skills = [
    ("you", "python", 4),
    ("you", "sql", 3),
]

for candidato, skill, proficiency in candidate_skills:
    conn.execute("""
        insert into dim_candidate_skill (candidato, skill_name_normalized, proficiency, last_updated)
        select ?, ?, ?, current_date
        where not exists (
            select 1 
            from dim_candidate_skill
            where candidato = ? 
              and skill_name_normalized = ?
        )
    """, [candidato, skill, proficiency, candidato, skill])

print("Candidate skills inserted (idempotent).")