// Copyright (c) 2025, Gouri and contributors
// For license information, please see license.txt

frappe.query_reports["Maintenance Request Based On Status"] = {
	"filters": [
		 {
        "fieldname": "status",
        "label": __("Status"),
        "fieldtype": "Select",
        "options": "\nOpen\nIn Progress\nIn Review\nCompleted",
        "default": "Monthly"
    },

	]
};
