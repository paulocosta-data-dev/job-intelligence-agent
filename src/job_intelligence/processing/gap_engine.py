import duckdb
import os
from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.getenv("DB_PATH", "/data/job_intelligence.duckdb")

conn = duckdb.connect(DB_PATH)

conn.execute("""
insert into fact_skill_gap
select
    'you' as candidato,
    j.vaga_url,
    j.skill_name_normalized,
    case
        when c.skill_name_normalized is null then 1.0
        else 1 - (c.proficiency / 5.0)
    end as gap_score,
    current_date
from fact_job_skill j
left join dim_candidate_skill c
    on j.skill_name_normalized = c.skill_name_normalized
    and c.candidato = 'you'
where not exists (
    select 1
    from fact_skill_gap g
    where g.candidato = 'you'
      and g.vaga_url = j.vaga_url
      and g.skill_name_normalized = j.skill_name_normalized
);
""")

print("Gap calculation complete.")