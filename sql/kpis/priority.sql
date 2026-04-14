select
    s.skill_name_normalized,
    count(*) as demand,
    avg(g.gap_score) as gap,
    count(*) * avg(g.gap_score) as priority_score
from fact_job_skill j
join dim_skill s using (skill_id)
join fact_skill_gap g using (skill_id, vaga_url)
where g.candidato = 'you'
group by s.skill_name_normalized
order by priority_score desc
limit 10;