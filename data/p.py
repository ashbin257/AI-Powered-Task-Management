import pandas as pd
import requests
import random
from requests.auth import HTTPBasicAuth

email = "email"
api_token = "token"
domain = "domain"
project_key = "TM" 
df = pd.read_csv("C:/Users/ashbi/OneDrive/Desktop/tech/ai_powered_tesk_management_system/data/data.csv")

# Priority options
PRIORITY_OPTIONS = ["High", "Medium", "Low"]

# Auth and headers
auth = HTTPBasicAuth(email, api_token)
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
} 

# Load task data
df = pd.read_csv(df)
if 'Issue Key' not in df.columns:
    raise ValueError("CSV must contain 'Issue Key' column")

# Update each task
for issue_key in df['Issue Key']:
    priority = random.choice(PRIORITY_OPTIONS)
    url = f"{domain}/rest/api/3/issue/{issue_key}"
    payload = {
        "fields": {
            "priority": {
                "name": priority
            }
        }
    }

    response = requests.put(url, json=payload, headers=headers, auth=auth)
    if response.status_code == 204:
        print(f"✅ {issue_key}: Priority set to {priority}")
    else:
        print(f"❌ {issue_key}: Failed ({response.status_code}) - {response.text}")
