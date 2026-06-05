# Copyright (c) 2026, GreyCube Technologies and contributors
# For license information, please see license.txt

import frappe
from erpnext.accounts.report.trial_balance.trial_balance import execute as tb_execute


def execute(filters=None):
	columns, data = [], []

	columns= get_columns()
	data = get_data(filters)

	return columns, data

def get_columns():
	return [
		{
			"fieldname": "account",
			"label": ("Account"),
			"fieldtype": "Link",
			"options": "Account",
			"width": 300,
		},
		{
			"fieldname": "currency",
			"label": ("Currency"),
			"fieldtype": "Link",
			"options": "Currency",
			"hidden": 1,
		},
		{
			"fieldname": "opening_debit",
			"label": ("Opening (Dr)"),
			"fieldtype": "Currency",
			"options": "currency",
			"width": 120,
		},
		{
			"fieldname": "opening_credit",
			"label": ("Opening (Cr)"),
			"fieldtype": "Currency",
			"options": "currency",
			"width": 120,
		},
		{
			"fieldname": "debit",
			"label": ("Debit"),
			"fieldtype": "Currency",
			"options": "currency",
			"width": 120,
		},
		{
			"fieldname": "credit",
			"label": ("Credit"),
			"fieldtype": "Currency",
			"options": "currency",
			"width": 120,
		},
		{
			"fieldname": "closing_debit",
			"label": ("Closing (Dr)"),
			"fieldtype": "Currency",
			"options": "currency",
			"width": 120,
		},
		{
			"fieldname": "closing_credit",
			"label": ("Closing (Cr)"),
			"fieldtype": "Currency",
			"options": "currency",
			"width": 120,
		},
	]

def get_data(filters):
	
	tb_report_data = tb_execute(filters)
 
	all_leaf_docs = frappe.get_all("Account", fields=["name"], filters={"is_group":0})

	leaf_accounts = []
	return_data = []
 
	for item in all_leaf_docs:
		leaf_accounts.append(item["name"])
  
	for row in tb_report_data[1]:
		if row.get("account") in leaf_accounts:
			row["indent"] = 0
			return_data.append(row)
 
	return return_data