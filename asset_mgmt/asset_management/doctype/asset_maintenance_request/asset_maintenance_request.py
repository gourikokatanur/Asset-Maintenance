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
				sub=f"Urgent Maintenance Request{self.name}"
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
        "asset": doc.asset,
        "asset_maintenance_request": doc.name,
      
    })

    task.insert(ignore_permissions=True)

   
    supervisors = frappe.db.sql("""
        SELECT DISTINCT parent FROM `tabHas Role`
        WHERE role='Maintenance Team Supervisor'
    """, as_dict=True)
    for sup in supervisors:
        frappe.share.add_docshare("Task", task.name, sup.parent, write=1, notify=1)

    doc.db_set("status", "In Progress")

    return task.name



def update_request_on_task_completion(doc, method):
    if doc.status == "Completed" and doc.asset_maintenance_request:
        req = frappe.get_doc("Asset Maintenance Request", doc.asset_maintenance_request)

       
        if req.request_date and req.expected_completion_date:
            req.resolution_time = (
                get_datetime(req.expected_completion_date) - get_datetime(req.request_date)
            ).days 

        req.status = "In Review"
        req.save(ignore_permissions=True)
