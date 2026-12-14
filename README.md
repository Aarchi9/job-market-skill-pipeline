# Job Market Skill Pipeline

## Problem Statement
Computer Science students and fresh graduates targeting entry-level data roles (Data Engineer, Data Analyst, Analytics Engineer) often struggle to identify which technical skills are genuinely in demand versus outdated buzzwords. Job descriptions are scattered across platforms and filled with noisy requirements, making it difficult to prioritize what to learn and build projects around. 

This project builds an end-to-end ELT data pipeline that ingests live job postings, extracts and normalizes required technical skills, and models them into an analytical warehouse to give fresher candidates data-backed clarity on market demand.

## Key Business Questions
1. **Top In-Demand Skills:** What are the top 10 most frequently requested technical skills and tools for entry-level/fresher data roles?
2. **Skill Co-Occurrence:** Which skill pairs appear together most often (e.g., Python + SQL, Airflow + dbt) to guide end-to-end portfolio project stacks?
3. **Work Mode Distribution:** What is the breakdown of Remote, Hybrid, and Onsite opportunities available for junior data positions?
4. **Compensation by Skill:** How do advertised salary bands vary across different core tech stacks (e.g., cloud platforms or orchestration tools)?
5. **Hiring Velocity Trends:** How does the weekly volume of new fresher data job postings fluctuate over time?

## V1 Architecture
![V1 Architecture](docs/architecture_v1.png)