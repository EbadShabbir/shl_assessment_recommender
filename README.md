# SHL Assessment Recommendation Engine

## Overview
This project implements an **assessment recommendation engine** using a representative subset of SHL’s product catalogue.  
Given a hiring requirement (job role, skills, seniority, and time constraints), the system recommends a **ranked list of suitable assessments** along with **transparent explanations**.

The focus is on **decision logic, robustness, and explainability**, with light use of machine learning where it adds real value.

---

## Problem Statement
Hiring teams must select appropriate assessments from a large catalogue while considering:
- required job skills
- role and seniority
- assessment duration constraints

Manual selection is time-consuming and inconsistent.  
This system automates assessment selection in a structured and auditable manner.

---

## System Design

### Input
The system accepts job requirements either from:
- a predefined JSON file, or
- **interactive command-line input**

Job inputs include:
- Job role
- Required skills
- Seniority level (entry / mid / senior)
- Maximum allowed assessment time

---

### Assessment Catalogue
- Uses a **representative subset** of SHL assessments
- Metadata is manually curated for demonstration purposes
- No proprietary or internal SHL data is used

Each assessment includes:
- skills measured
- target roles
- seniority level
- duration

---

## Recommendation Logic

### Scoring Components
Each assessment is scored using the following components:

```

Final Score =
0.5 × Skill Match

* 0.2 × Role Match
* 0.2 × Seniority Match
  − 0.1 × Time Penalty

````

### Skill Matching (ML-augmented)
Skill relevance is computed using:
- **Exact keyword overlap** (rule-based)
- **Semantic similarity** using pre-trained sentence embeddings  
  (`sentence-transformers/all-MiniLM-L6-v2`)

The stronger signal is used to ensure robustness to:
- typos
- sparse inputs
- non-exact skill descriptions

No model training or fine-tuning is performed.

---

### Constraints
- Assessments exceeding the allowed time are filtered out
- Unseen roles or malformed inputs degrade gracefully rather than failing

---

## Explainability
Each recommendation includes a human-readable explanation describing:
- matched or semantically related skills
- role suitability
- seniority alignment
- assessment duration

This ensures transparency and auditability, which are critical in hiring systems.

---

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
````

### 2. Run the system

```bash
python app.py
```

You will be prompted to enter job details interactively.

---

## Project Structure

```
data/        Assessment catalogue and sample jobs
src/         Core logic (parsing, scoring, ranking, explanation)
app.py       End-to-end execution pipeline
```

---

## Assumptions

* The assessment catalogue is a representative subset for demonstration
* Metadata is manually curated
* The system is designed to showcase logic and structure, not production deployment

---

## Future Improvements

* Learning-to-rank using historical interaction data
* Bias and fairness evaluation
* API-based deployment
* User feedback loop for continuous improvement

---

## Summary

This project demonstrates an **explainable, ML-augmented decision system** for assessment recommendation, emphasizing robustness, transparency, and practical applicability in hiring workflows.


