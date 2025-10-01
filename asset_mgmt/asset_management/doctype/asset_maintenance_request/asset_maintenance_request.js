// Copyright (c) 2025, Gouri and contributors
// For license information, please see license.txt

frappe.ui.form.on("Asset Maintenance Request", {
	refresh(frm) {
        frm.set_query("asset",function(){
            return{
                filters:{
                    status:"Submitted"
                }
            }
        })
        if (!frm.is_new() && frappe.user.has_role("Maintenance Team Supervisor")) {
            frm.add_custom_button(__('Create Maintenance Task'), function() {
                frappe.call({
                    method: "asset_mgmt.asset_management.doctype.asset_maintenance_request.asset_maintenance_request.api.create_maintenance_task",
                    args: {
                        docname: frm.doc.name
                    },
                    callback: function(r) {
                        if (!r.exc) {
                            frappe.msgprint(__('Maintenance Task Created: ' + r.message));
                            frm.reload_doc(); 
                        }
                    }
                });
            });
        }

	},
});
