import requests
import pandas as pd
from datetime import datetime


REPOS = [
    "dbt-labs/dbt-core",
    "duckdb/duckdb",
    "apache/airflow"
]


def fetch_repo_data(repo_name):
    url = f"https://api.github.com/repos/{repo_name}"
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Failed to fetch {repo_name}")
        return None

    data = response.json()

    return {
        "repo_name": repo_name,
        "stars": data.get("stargazers_count"),
        "forks": data.get("forks_count"),
        "open_issues": data.get("open_issues_count"),
        "watchers": data.get("watchers_count"),
        "language": data.get("language"),
        "created_at": data.get("created_at"),
        "updated_at": data.get("updated_at"),
        "snapshot_date": datetime.utcnow().date()
    }


def main():
    all_data = []

    for repo in REPOS:
        repo_data = fetch_repo_data(repo)
        if repo_data:
            all_data.append(repo_data)

    df = pd.DataFrame(all_data)

    output_path = "data/github_repos.csv"
    df.to_csv(output_path, index=False)

    print(f"Data saved to {output_path}")
    print(df)


if __name__ == "__main__":
    main()
