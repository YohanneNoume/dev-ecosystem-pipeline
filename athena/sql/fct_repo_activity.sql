type: sql
name: fct_repo_activity
connection: athena.dev-ecosystem

sql: |
  CREATE OR REPLACE TABLE ecosystem_db.fct_repo_activity AS
  SELECT 
    repo_name,
    TRY_CAST(snapshot_date AS DATE) as snapshot_date,
    stars,
    forks,
    open_issues,
    LAG(stars, 1) OVER (PARTITION BY repo_name ORDER BY snapshot_date) as prev_stars,
    stars - LAG(stars, 1) OVER (PARTITION BY repo_name ORDER BY snapshot_date) as daily_new_stars
  FROM stg_github_repos;

depends_on:
  - github_repos_seed