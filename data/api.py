import requests
from requests.auth import HTTPBasicAuth
import random


email = "email"
api_token = "token"
domain = "domain"
project_key = "TM" 

# Sample task content
summary_templates = [
    "Fix login bug",
    "Implement task classifier",
    "Refactor workload balancer",
    "Design dashboard UI", 
    "Optimize model performance"
]

description_templates = [
    "This task needs to be addressed in the sprint.",
    "Urgent bug fix required before deployment.",
    "Assigned based on historical task data.",
    "Enhance classifier accuracy using BERT.",
    "Design frontend dashboard for output summary."
]

# Request setup
url = f"https://{domain}/rest/api/3/issue"
auth = HTTPBasicAuth(email, api_token)
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

# Create multiple tasks
for _ in range(5):  # Change the range to create more tasks
    summary = random.choice(summary_templates)
    description_text = random.choice(description_templates)
    
    issue_data = {
        "fields": {
            "project": {
                "key": project_key
            },
            "summary": summary,
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "type": "text",
                                "text": description_text
                            }
                        ]
                    }
                ]
            },
            "issuetype": {
                "name": "Task"
            },
            "priority": {
                "name": random.choice(["High", "Medium", "Low"])
            }
        }
    }

    response = requests.post(url, headers=headers, json=issue_data, auth=auth)
    
    if response.status_code == 201:
        print(f"✅ Created: {response.json()['key']}")
    else:
        print(f"❌ Failed: {response.status_code} - {response.text}")


