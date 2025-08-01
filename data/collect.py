import requests
import random
import time
import pandas as pd
from requests.auth import HTTPBasicAuth

email = "email"
api_token = "token"
domain = "domain"
project_key = "TM" 

auth = HTTPBasicAuth(email, api_token)
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
} 

# ✅ Base URLs
create_url = f"https://{domain}/rest/api/3/issue"
search_url = f"https://{domain}/rest/api/3/search"


tasks_pool = [
    # DevOps & Infra
    "Set up CI/CD pipeline", "Add Docker support", "Configure Kubernetes cluster",
    "Deploy on AWS EC2", "Create Helm charts", "Integrate GitHub Actions",

    # ML & NLP
    "Train XGBoost classifier", "Apply GridSearchCV for tuning", "Extract TF-IDF features",
    "Preprocess NLP text", "Visualize embeddings with t-SNE", "Implement task classifier",
    "Evaluate GPT for task routing", "Benchmark LLM classifiers", "Review transformer models",

    # Frontend
    "Improve mobile UI responsiveness", "Add dark mode", "Fix broken UI in modal",
    "Redesign Kanban layout", "Add user profile page", "Update dashboard theme",
    "Add comments section", "Create interactive graphs for analytics",

    # Backend
    "Patch memory leak in ML model", "Resolve crash on dashboard", "Handle null pointer exception",
    "Secure environment variables", "Optimize database queries", "Integrate Redis caching",

    # Integration
    "Integrate Slack notifications", "Connect Jira with GitHub", "Set up API rate limiter",
    "Document REST API endpoints", "Add JWT authentication", "Implement OAuth2 login",

    # Documentation
    "Write API usage guide", "Create onboarding docs", "Document data schema",
    "Generate architecture diagrams", "Write README and usage instructions",

    # Research & Analysis
    "Read paper on task assignment AI", "Explore few-shot learning techniques",
    "Compare TF-IDF with Word2Vec", "Analyze feature importance using SHAP",

    # Data Engineering
    "Create ETL pipeline for tasks", "Automate task ingestion script", "Export tasks to CSV",
    "Connect PostgreSQL to dashboard", "Write data cleaning functions",

    # Misc
    "Add setup steps in documentation", "Configure alerting system", "Optimize build time",
    "Run unit tests on classifier", "Prepare dataset summary report", "Add pagination to task view"
]


priorities = ["High", "Medium", "Low"]
statuses = ["To Do", "In Progress", "Done"]
total_issues = 500

# 🚀 Create tasks
print(f"🔁 Creating {total_issues} synthetic tasks...")

for i in range(total_issues):
    summary = random.choice(tasks_pool)
    priority = random.choice(priorities)
    status = random.choice(statuses)

    issue_data = {
        "fields": {
            "project": {"key": project_key},
            "summary": summary,
            "issuetype": {"name": "Task"},
            "priority": {"name": priority},
            "description": {
                "type": "doc",
                "version": 1,
                "content": [{
                    "type": "paragraph",
                    "content": [{
                        "type": "text",
                        "text": f"This is a synthetic task for '{summary}'"
                    }]
                }]
            }
        }
    }

    response = requests.post(create_url, headers=headers, json=issue_data, auth=auth)

    if response.status_code == 201:
        issue_key = response.json()['key']
        print(f"✅ Created: {issue_key} - {summary}")
    else:
        print(f"❌ Error {response.status_code}: {response.text}")

    time.sleep(0.5)  # Respect API rate limits

# 📦 Fetch and export tasks
print("\n📦 Fetching created tasks for export...")

all_issues = []
start_at = 0
max_results = 100

while True:
    query = {
        "jql": f"project={project_key} ORDER BY created ASC",
        "startAt": start_at,
        "maxResults": max_results
    }

    response = requests.get(search_url, headers=headers, params=query, auth=auth)
    if response.status_code != 200:
        print(f"❌ Fetch error {response.status_code}: {response.text}")
        break

    data = response.json()
    issues = data.get('issues', [])
    all_issues.extend(issues)

    if start_at + max_results >= data['total']:
        break

    start_at += max_results
    time.sleep(0.3)

print(f"✅ Total tasks fetched: {len(all_issues)}")

task_data = []
for issue in all_issues:
    fields = issue['fields']
    task_data.append({
        "Issue Key": issue['key'],
        "Summary": fields.get('summary', ''),
        "Priority": fields['priority']['name'] if fields.get('priority') else "None",
        "Status": fields['status']['name'] if fields.get('status') else "None",
        "Due Date": fields.get('duedate', 'None'),
        "Created": fields.get('created', '')[:10]
    })

df = pd.DataFrame(task_data)
df.to_csv("data.csv", index=False)
print("✅ Exported full task list to 'data.csv'")
