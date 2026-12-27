import re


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
