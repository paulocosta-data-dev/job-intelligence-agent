-- DIM SKILL
create table if not exists dim_skill (
    skill_name_normalized text primary key,
    skill_category text
);

-- JOB SKILLS
create table if not exists fact_job_skill (
    vaga_url text,
    skill_name_normalized text,
    data_recolha date,
    is_required boolean,
    primary key (vaga_url, skill_name_normalized)
);

-- CANDIDATE SKILLS
create table if not exists dim_candidate_skill (
    candidato text,
    skill_name_normalized text,
    proficiency integer,
    last_updated date,
    primary key (candidato, skill_name_normalized)
);

-- SKILL GAP
create table if not exists fact_skill_gap (
    candidato text,
    vaga_url text,
    skill_name_normalized text,
    gap_score float,
    data_recolha date,
    primary key (candidato, vaga_url, skill_name_normalized)
);