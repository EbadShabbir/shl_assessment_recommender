from src.parser import load_assessments, load_jobs

assessments = load_assessments("data/assessments.json")
jobs = load_jobs("data/sample_jobs.json")

print("Loaded", len(assessments), "assessments")
print("Loaded", len(jobs), "jobs")
