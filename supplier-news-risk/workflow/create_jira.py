#  supplier-news-risk/workflow/create_jira.py

from services.jira import create_jira_issue

def create_jira_for_suppliers(suppliers):
    """
    Create Jira issues:
    - One per High risk supplier
    - If none, fallback issue
    """
    high_risk_suppliers = [s for s in suppliers if s.get("risk_level", "").lower() == "high"]

    if high_risk_suppliers:
        for supplier in high_risk_suppliers:
            summary = f"🚨 Supplier High Risk Alert: {supplier.get('supplier_name')} ({supplier.get('supplier_id')})"
            description = f"""
Supplier: {supplier.get('supplier_name')} ({supplier.get('supplier_id')})
Risk Level: {supplier['risk_level']} (Score: {supplier['risk_score']})
Reason: {supplier['reason']}

Country: {supplier.get('country')}
Contact: {supplier.get('contact_email')}
Contract ID: {supplier.get('contract_id')}
Last Audit: {supplier.get('last_audit_date')}
Backup Supplier: {supplier.get('backup_supplier')}
"""
            create_jira_issue(summary, description.strip(), supplier.get("articles"))
    else:
        # Fallback issue if no High risk suppliers
        summary = "Supplier Risk Report: No High Risk Suppliers"
        description = "Checked all suppliers, but no High risk suppliers were found in the latest sheet."
        create_jira_issue(summary, description)
