import pandas as pd
from datetime import datetime, timedelta
import random


JOB_TITLES = [
    "Data Engineer",
    "Machine Learning Engineer",
    "Analytics Engineer",
    "Data Analyst"
]

COMPANIES = [
    "Google",
    "Amazon",
    "Meta",
    "Netflix",
    "Airbnb",
    "Shopify"
]

LOCATIONS = [
    "USA",
    "Canada",
    "Remote",
    "UK",
    "Germany"
]

TECH_KEYWORDS = [
    "dbt",
    "airflow",
    "spark",
    "python",
    "sql"
]


def generate_jobs(n=50):
    jobs = []

    for _ in range(n):
        job = {
            "job_title": random.choice(JOB_TITLES),
            "company": random.choice(COMPANIES),
            "location": random.choice(LOCATIONS),
            "tech_keyword": random.choice(TECH_KEYWORDS),
            "posting_date": datetime.utcnow().date() - timedelta(days=random.randint(0, 30))
        }
        jobs.append(job)

    return pd.DataFrame(jobs)


def main():
    df = generate_jobs(100)

    output_path = "data/jobs.csv"
    df.to_csv(output_path, index=False)

    print(f"Jobs data saved to {output_path}")
    print(df.head())


if __name__ == "__main__":
    main()
