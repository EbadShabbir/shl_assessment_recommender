from src.parser import load_assessments, load_jobs
from src.recommender import recommend_assessments

assessments = load_assessments("data/assessments.json")
jobs = load_jobs("data/sample_jobs.json")

job = jobs[0]  # Data Analyst

recs = recommend_assessments(job, assessments, top_k=3)

for r in recs:
    print(r["assessment_name"], "->", r["scores"]["final_score"])
