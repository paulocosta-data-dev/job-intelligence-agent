import duckdb
import os
from datetime import date
from dotenv import load_dotenv
from job_intelligence.utils.skill_normalizer import normalize_skill

load_dotenv()

DB_PATH = os.getenv("DB_PATH", "/data/job_intelligence.duckdb")

conn = duckdb.connect(DB_PATH)

# mock jobs
jobs = [
    ("job_1", ["python", "sql", "dbt"]),
    ("job_2", ["python", "snowflake"]),
]

for job_id, skills in jobs:
    for skill in skills:
        skill = normalize_skill(skill)

        # insert skill if not exists
        conn.execute("""
            insert into dim_skill (skill_name_normalized)
            select ?
            where not exists (
                select 1 from dim_skill where skill_name_normalized = ?
            )
        """, [skill, skill])

        # insert job-skill if not exists
        conn.execute("""
            insert into fact_job_skill (vaga_url, skill_name_normalized, data_recolha, is_required)
            select ?, ?, ?, true
            where not exists (
                select 1
                from fact_job_skill
                where vaga_url = ? and skill_name_normalized = ?
            )
        """, [job_id, skill, date.today(), job_id, skill])

print("Mock jobs inserted.")