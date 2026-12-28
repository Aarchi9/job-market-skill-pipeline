import requests
import os
import json
from dotenv import load_dotenv
load_dotenv()

APP_ID = os.getenv("APP_ID")
APP_KEY = os.getenv("APP_KEY")
if not APP_ID or not APP_KEY:
    raise ValueError("missing APP_ID or APP_KEY in .env")


params = {
    "app_id": APP_ID,
    "app_key": APP_KEY,
    "results_per_page": 5,
    "what": "data engineer",
}
response = requests.get("https://api.adzuna.com/v1/api/jobs/in/search/1",params=params,timeout=30)

response.raise_for_status()
data = response.json()
print(response.status_code)
print(type(data))
print(data.keys())

# print(type(data["results"]))
# print(len(data["results"]))
# print(type(data["results"][0]))
# print(data["results"][0].keys())

job = data["results"][0]

print(job["company"].keys())
print(job["location"].keys())
print(job["category"].keys())

with open("data/sample_job_response.json","w") as file:
    json.dump(data,file,indent=4)