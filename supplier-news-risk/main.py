#  supplier-news-risk/main.py

from workflow.fetch_suppliers import fetch_suppliers
from workflow.fetch_news import fetch_news_for_supplier
from workflow.analyze_risk import analyze_supplier_risk
from workflow.notify_slack import notify_slack
from workflow.create_jira import create_jira_for_suppliers


def run():
    suppliers = fetch_suppliers()
    analyzed_suppliers = []

    for supplier in suppliers:
        articles = fetch_news_for_supplier(supplier)
        analyzed = analyze_supplier_risk(supplier, articles)
        notify_slack(analyzed)
        analyzed_suppliers.append(analyzed)  # collect results

    # now pass full list, not one dict
    create_jira_for_suppliers(analyzed_suppliers)


if __name__ == "__main__":
    run()
