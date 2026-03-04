#  supplier-news-risk/services/slack.py

import requests
import config.settings as settings

def post_slack(payload: dict):
    """
    Post a JSON payload to Slack (supports Block Kit).
    """
    if not settings.SLACK_WEBHOOK:
        return
    requests.post(settings.SLACK_WEBHOOK, json=payload)

