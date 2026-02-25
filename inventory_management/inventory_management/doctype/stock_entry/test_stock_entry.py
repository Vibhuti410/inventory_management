# Copyright (c) 2026, vibhuti and Contributors
# See license.txt

from pydoc import doc

import frappe
from frappe.tests import IntegrationTestCase
from inventory_management.inventory_management.doctype import item, stock_entry, warehouse


# On IntegrationTestCase, the doctype test records and all
# link-field test record dependencies are recursively loaded
# Use these module variables to add/remove to/from that list
EXTRA_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]
IGNORE_TEST_RECORD_DEPENDENCIES = []  # eg. ["User"]



class IntegrationTestStockEntry(IntegrationTestCase):

	def test_simple_receipt(self):
		"""
		Test a simple receipt of items in the warehouse.
		1. Create a Stock Entry with purpose as "Receipt" and few items.
		2. Submit the Stock Entry.
		3. Check if Stock Ledger Entry is created with correct values.
		"""
		item = frappe.get_doc({
			"doctype": "Item",
			"item_name": "Test Item",
			"item_code": "Test Item"
		})
		item.insert()

		warehouse = frappe.get_doc({
			"doctype": "Warehouse",
			"warehouse_name": "Andheri",
			"address": "Andheri, Mumbai",
			"is_group": 0
		})
		warehouse.insert()

		stock_entry = frappe.get_doc({
			"doctype": "Stock Entry",
			"purpose": "Receipt",
			"posting_date": frappe.utils.today(),
			"items": [
				{
					"item": item.name,
					"qty": 20,
					"rate": 200,
					"target_warehouse": warehouse.name,
				}
			]
		})
		stock_entry.insert()
		stock_entry.submit()

		results = frappe.db.sql(""" select sum(actual_qty), sum(stock_value)
				  from `tabStock Ledger Entry`
				  where item = %s and warehouse = %s""", 
				  (item.name, warehouse.name)
				  )
		
		self.assertEqual(results[0][0], 20)
		self.assertEqual(results[0][1], 4000)

	def test_second_receipt(self):

		item = frappe.get_doc( {
			"doctype": "Item",
			"item_name": "Test Item 2",
			"item_code": "Test Item 2"
		})
		item.insert()

		warehouse = frappe.get_doc({
			"doctype": "Warehouse",
			"warehouse_name": "Andheri",
			"address": "Andheri, Mumbai",
			"is_group": 0
		})
		warehouse.insert()

		stock_entry_1 = frappe.get_doc({
			"doctype": "Stock Entry",
			"purpose": "Receipt",
			"posting_date": frappe.utils.today(),
			"items": [
				{
					"item": item.name,
					"qty": 20,
					"rate": 200,
					"target_warehouse": warehouse.name,
				}
			]
		})
		stock_entry_1.insert()
		stock_entry_1.submit()

		stock_entry_2 = frappe.get_doc({
			"doctype": "Stock Entry",
			"purpose": "Receipt",
			"posting_date": frappe.utils.today(),
			"items": [
				{
					"item": item.name,
					"qty": 20,
					"rate": 300,
					"target_warehouse": warehouse.name,
				}
			]
		})
		stock_entry_2.insert()
		stock_entry_2.submit()

		results = frappe.db.sql(""" select sum(actual_qty), sum(stock_value)
				  from `tabStock Ledger Entry`
				  where item = %s and warehouse = %s""",
				  (item.name, warehouse.name)
				  )
		
		self.assertEqual(results[0][0], 40)
		self.assertEqual(results[0][1], 10000)

		

	
	





