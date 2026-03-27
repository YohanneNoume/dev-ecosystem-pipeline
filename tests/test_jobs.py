from scripts.ingest_jobs import generate_jobs

def test_generate_jobs():
    df = generate_jobs(10)
    assert len(df) == 10
    assert "job_title" in df.columns