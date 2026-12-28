import os
import requests
from dotenv import load_dotenv
import time
import json
from pathlib import Path
from datetime import datetime

def fetch_jobs_page(role,country,page):
    load_dotenv()

    app_id = os.getenv("APP_ID")
    app_key = os.getenv("APP_KEY")

    if not app_id or not app_key:
        raise ValueError("Missing ADZUNA_APP_ID or ADZUNA_APP_KEY environment variables.")

    endpoint=f"https://api.adzuna.com/v1/api/jobs/{country}/search/{page}"

    params = {
        "app_id": app_id,
        "app_key": app_key,
        "what":role,
        "results_per_page":10
        }

    response = requests.get(endpoint,params=params,timeout=15)

    response.raise_for_status()
    data = response.json()

    return data

# print(type(result))
# print(result.keys())
# print(len(result["results"]))

def fetch_multiple_pages(role,country,total_pages):
    pages_succeeded = 0
    all_jobs=[]
    for page in range(1,total_pages+1):
        try:
            page_data = fetch_jobs_page(role,country,page)
            page_jobs=page_data["results"]
            all_jobs.extend(page_jobs)
            pages_succeeded +=1
            if page < total_pages:
                time.sleep(1)
        except requests.RequestException as e:
            print(f"Error fetching page {page}: {e}")
            continue
    return all_jobs,pages_succeeded

# jobs = fetch_multiple_pages("Data Engineer", "in", 3)
# print("Total jobs:", len(jobs))
# print("First job:", jobs[0]["title"])

def save_raw_jobs(jobs):
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True,exist_ok=True)

    timestamp=datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    filename = f"jobs_{timestamp}.json"

    file_path = output_dir/filename

    with open(file_path,"w",encoding='utf-8') as file:
        json.dump(jobs,file,indent=2)

    return file_path

# jobs = fetch_multiple_pages("Data Engineer", "in", 3)
# saved_file = save_raw_jobs(jobs)
# print("Saved to:", saved_file)

start_time = time.time()
jobs,pages_succeeded=fetch_multiple_pages("Data Engineer","in",3)
saved_file=save_raw_jobs(jobs)
print(saved_file)
end_time = time.time()
execution_time= end_time - start_time
print("Total jobs fetched:", len(jobs))
print("Pages succeeded:", pages_succeeded)
print("Output file:", saved_file)
print("Execution time:", execution_time, "seconds")