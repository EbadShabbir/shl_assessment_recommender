from src.parser import load_assessments, load_jobs
from src.recommender import recommend_assessments
from src.explain import generate_explanation


from src.parser import load_assessments
from src.recommender import recommend_assessments
from src.explain import generate_explanation


def get_job_from_cli():
    print("\nEnter Job Details")
    role = input("Job role: ").strip()
    skills = input("Required skills (comma separated): ").strip()
    seniority = input("Seniority (entry/mid/senior): ").strip().lower()
    if seniority not in {"entry", "mid", "senior"}:
        print("⚠️ Invalid seniority entered. Defaulting to 'entry'.")
    seniority = "entry"
    max_time = int(input("Max assessment time (minutes): ").strip())

    job = {
        "job_id": "cli_job",
        "role": role,
        "skills_required": [s.strip() for s in skills.split(",")],
        "seniority": seniority,
        "max_assessment_time": max_time
    }
    return job


def run_pipeline():
    assessments = load_assessments("data/assessments.json")

    job = get_job_from_cli()

    print("\n" + "=" * 60)
    print(f"Role: {job['role']}")
    print(f"Seniority: {job['seniority']}")
    print(f"Max Time: {job['max_assessment_time']} mins")
    print("=" * 60)

    recommendations = recommend_assessments(job, assessments, top_k=3)

    for idx, rec in enumerate(recommendations, start=1):
        assessment = next(
            a for a in assessments if a["id"] == rec["assessment_id"]
        )

        explanation = generate_explanation(
            job, assessment, rec["scores"]
        )

        print(f"\n{idx}. {rec['assessment_name']}")
        print(f"   Score: {rec['scores']['final_score']}")
        print(f"   Explanation: {explanation}")


if __name__ == "__main__":
    run_pipeline()
