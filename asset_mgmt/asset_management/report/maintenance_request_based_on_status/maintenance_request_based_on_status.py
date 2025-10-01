import frappe
from frappe import _

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    chart = get_chart_data(data)
    return columns, data, None, chart

def get_columns():
    return [
        _("Status") + ":Data:200",
        _("Counts") + ":Int:120"
    ]

def get_data(filters):
    data = []
    conditions = get_conditions(filters)
    
    
    
    query = f"""SELECT status, COUNT(name) as requests
            FROM `tabAsset Maintenance Request`
            {conditions}
            GROUP BY status
            """
    requests_by_status = frappe.db.sql(query, as_dict=True)
	# print('reu',requests_by_status)
    
    for entry in requests_by_status:
        data.append([entry.status, entry.requests])

    return data



def get_chart_data(data):
    # You can implement chart data if needed for responses by status
    return None
def get_conditions(filters):
    conditions = []
    if filters:
        if filters.get('status'):
            conditions.append(f'status = "{filters.status}"')
        

    if conditions:
        return 'WHERE ' + ' AND '.join(conditions)
    return ''