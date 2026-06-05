import frappe
import json

@frappe.whitelist()
def prepare_gl_report_data_for_print(report_filters):
	# If filters are in string convert it to dict
	if isinstance(report_filters, str):
		report_filters = json.loads(report_filters)
	else:
		report_filters = report_filters	
	report_filters = frappe._dict(report_filters)

	from acct_report.acct_report.report.general_ledger_custom.general_ledger_custom import execute as gl_execute

	all_child_account_doc = frappe.db.sql_list(
		"""
			SELECT
				name
			FROM
				`tabAccount`
			WHERE
				is_group = 0
		""")

	all_account_report_data = []
	
	for account in all_child_account_doc:
		filter_account_name_list = []
		filter_account_name_list.append(account)
		report_filters["account"] = filter_account_name_list 
		
		execute_data = gl_execute(report_filters)[1]

		prepared_execute_data = {
			"account_name": account,
			"account_data": execute_data,
			"date": {
				"from": report_filters["from_date"],
				"to": report_filters["to_date"]
			}
		}

		all_account_report_data.append(prepared_execute_data)

		# frappe.publish_progress(all_child_account_doc.index(account)/len(all_child_account_doc) * 200, title='Fetching all Accounts', description='')

	html = frappe.render_template("acct_report/templates/gl_report_print.html", {
		"report_data": all_account_report_data
	})

	# Page dimensions
	options = {
		"orientation": "Landscape",
	}

	from frappe.utils.pdf import get_pdf
	
	pdf = get_pdf(html, options)
	
	frappe.local.response.filename = "{name}.pdf".format(
		name="Account".replace(" ", "-").replace("/", "-")
	)
	frappe.local.response.filecontent = pdf
	frappe.local.response.type = "pdf"