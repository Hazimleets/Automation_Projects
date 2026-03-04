# supplier-news-risk/services/jira.py

import os
import requests
from dotenv import load_dotenv

load_dotenv()

JIRA_URL = os.getenv("JIRA_BASE")
JIRA_EMAIL = os.getenv("JIRA_EMAIL")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")
JIRA_PROJECT_KEY = os.getenv("JIRA_PROJECT_KEY")
JIRA_ISSUE_TYPE = os.getenv("JIRA_ISSUE_TYPE", "Task")  # fallback to Task


def build_description_adf(description_text, articles=None):
    """
    Build Jira ADF description with optional articles.
    """
    content = [
        {
            "type": "paragraph",
            "content": [{"type": "text", "text": description_text}],
        }
    ]

    # Add articles if present
    if articles:
        content.append(
            {
                "type": "heading",
                "attrs": {"level": 2},
                "content": [{"type": "text", "text": "Recent Articles"}],
            }
        )
        for art in articles:
            line = f"{art.get('title')} ({art.get('url')})"
            content.append(
                {"type": "paragraph", "content": [{"type": "text", "text": line}]}
            )

    # Subtasks placeholder
    content.append(
        {
            "type": "heading",
            "attrs": {"level": 2},
            "content": [{"type": "text", "text": "Subtasks"}],
        }
    )
    content.append({"type": "paragraph", "content": [{"type": "text", "text": "Add subtask"}]})

    # Linked work items placeholder
    content.append(
        {
            "type": "heading",
            "attrs": {"level": 2},
            "content": [{"type": "text", "text": "Linked work items"}],
        }
    )
    content.append(
        {"type": "paragraph", "content": [{"type": "text", "text": "Add linked work item"}]}
    )

    return {"type": "doc", "version": 1, "content": content}


def create_jira_issue(summary, description, articles=None):
    """
    Create a Jira issue with structured ADF description.
    """
    url = f"{JIRA_URL}/rest/api/3/issue"
    auth = (JIRA_EMAIL, JIRA_API_TOKEN)

    payload = {
        "fields": {
            "project": {"key": JIRA_PROJECT_KEY},
            "summary": summary,
            "description": build_description_adf(description, articles),
            "issuetype": {"name": JIRA_ISSUE_TYPE},
        }
    }

    print("---- JIRA DEBUG ----")
    print("Payload:", payload)

    response = requests.post(
        url,
        json=payload,
        auth=auth,
        headers={"Accept": "application/json", "Content-Type": "application/json"},
    )
    print("Status Code:", response.status_code)
    print("Response:", response.text)
    print("--------------------")

    if response.status_code == 201:
        issue_key = response.json()["key"]
        print(f"✅ Jira issue created: {issue_key}")
        return issue_key
    else:
        print("❌ Jira issue creation failed.")
        return None
