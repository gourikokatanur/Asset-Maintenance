# Copyright (c) 2025, Gouri and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import get_datetime
from frappe.utils import now
class AssetMaintenanceRequest(Document):
	def after_insert(self):
		if self.priority=="Urgent":
			sql=frappe.db.sql("""
				SELECT DISTINCT r.parent
				FROM `tabHas Role` r
				WHERE r.role='Maintenance Team Supervisor'
				""")
			recipients=[u.parent for u in sql]
			if recipients:
				message=f"Maintenance Request with status Urgent Priority has been created for asset{self.asset_name}"
				sub=f"Urgent Maintenance Request {self.name}"
				frappe.sendmail(
					recipients=recipients,
					subject=sub,
					message=message
				)



@frappe.whitelist()
def create_maintenance_task(docname):
    doc = frappe.get_doc("Asset Maintenance Request", docname)

    task = frappe.get_doc({
        "doctype": "Task",
        "subject": f"{doc.asset}-{doc.maintenance_type}-{doc.name}",
        "priority": doc.priority,
        "expected_time": None, 
        "exp_end_date": doc.expected_completion_date,
        "custom_asset": doc.asset,
        "custom_asset_maintenance_request": doc.name,
      
    })

    task.insert(ignore_permissions=True)

 

    doc.db_set("status", "In Progress")
    doc.db_set("workflow_state", "In Progress")
    

    return task.name



from frappe.utils import get_datetime

def update_request_on_task_completion(doc, method):
    if doc.status == "Completed" and doc.custom_asset_maintenance_request:
        req = frappe.get_doc("Asset Maintenance Request", doc.custom_asset_maintenance_request)

        expected = doc.completed_on
        if req.request_date and expected:
            time_diff = get_datetime(expected) - get_datetime(req.request_date)
            req.resolution_time = time_diff.total_seconds() / 3600 

        req.status = "In Review"
        req.workflow_state = "In Review"
        req.save(ignore_permissions=True)

