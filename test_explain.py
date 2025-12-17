from src.parser import load_assessments, load_jobs
from src.scorer import compute_score
from src.explain import generate_explanation

assessments = load_assessments("data/assessments.json")
jobs = load_jobs("data/sample_jobs.json")

job = jobs[0]  # Data Analyst
assessment = assessments[0]  # Verify G+

scores = compute_score(job, assessment)
explanation = generate_explanation(job, assessment, scores)

print(explanation)
