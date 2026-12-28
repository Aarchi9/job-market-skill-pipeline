import json
import re
from transform.parse_skills import extract_skills

skill_keywords = {
    "Python": ["python"],
    "SQL": ["sql"],
    "PostgreSQL": ["postgresql", "postgres", "postgre"],
    "MySQL": ["mysql", "my sql"],
    "Excel": ["excel", "microsoft excel"],
    "Power BI": ["power bi", "powerbi", "microsoft power bi"],
    "Tableau": ["tableau"],
    "Apache Spark": ["apache spark", "spark", "pyspark"],
    "Apache Kafka": ["kafka", "kafka streams", "kafka connect"],
    "Apache Airflow": ["apache airflow", "airflow", "airflow dags"],
    "dbt": ["dbt", "data build tool"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure", "microsoft azure"],
    "Snowflake": ["snowflake", "snowflake data warehouse"],
    "Linux": ["linux", "linux operating system"]
}

def extract_skills(description):
    found_skills = set()
    if not description:
        return found_skills

    lower_case = description.lower()

    for key, value in skill_keywords.items():
        for keyword in value:
            if re.search(rf"\b{re.escape(keyword)}\b",lower_case):
                print(f"Matched keyword: {keyword}")
                print(f"Standardized skill: {key}")
                found_skills.add(key)

    return found_skills

with open("data/sample_job_response.json","r",encoding='utf-8') as file:
    data = json.load(file)
    # print(type(data))
    # print(data.keys())
    # print(len(data["results"]))
    jobs = data["results"]
    # print(type(jobs[0]))
    # print(jobs[0].keys())
    # print(jobs[0]["description"])

    for job in jobs:
        description = job.get("description")

        if description:
            skills = extract_skills(description)
        else:
            skills = set()

        #print(job["title"],skills)

        # print("Job:", job["title"])
        # print("Detected skills:", skills)

        print(extract_skills(None))
        print(extract_skills(""))
        print(extract_skills("Python developer with SQL experience"))
