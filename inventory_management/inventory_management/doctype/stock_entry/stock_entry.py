# Copyright (c) 2026, vibhuti and contributors
# For license information, please see license.txt

from unittest import result

import frappe
from frappe.model.document import Document


class StockEntry(Document):

	def on_submit(self):

		if self.purpose == "Receipt":
			for item in self.items:

				# 1. Fetch old balance here
				result = frappe.db.sql( """select sum(actual_qty), sum(stock_value) 
				from `tabStock Ledger Entry` 
				where item = %s and warehouse = %s""", 
				(item.item, item.target_warehouse) )

				if result[0][0] is not None:
					old_qty = result[0][0]
				else:
					old_qty = 0

				if result[0][1] is not None:
					old_value = result[0][1]
				else:
					old_value = 0

				# 2. Compute moving average rate here
				# moving_average_rate = (old_balance + new_value) / (old_qty + new_qty)
				purchase_value = item.qty * item.rate
				new_qty = old_qty + item.qty
				if new_qty > 0:
					new_rate = (old_value + purchase_value) / new_qty
				else:
					new_rate = item.rate

				movement_value = purchase_value

				#3. Stock Ledger Entry for receipt
				sle = frappe.new_doc("Stock Ledger Entry")
				sle.item = item.item
				sle.posting_date = self.posting_date
				sle.warehouse = item.target_warehouse
				sle.valuation_rate = new_rate
				sle.stock_value = movement_value
				sle.actual_qty = item.qty
				sle.stock_entry = self.name
				sle.insert()

		elif self.purpose == "Consume":
			for item in self.items:

				result = frappe.db.sql( """select sum(actual_qty), sum(stock_value)
				from `tabStock Ledger Entry` 
				where item = %s and warehouse = %s""", (item.item, item.source_warehouse) )
				old_qty = result[0][0] or 0
				old_value = result[0][1] or 0
	
				if old_qty < item.qty:
					frappe.throw(f"Not enough stock")

				current_rate = old_value / old_qty

				outgoing_value = item.qty * current_rate

				sle = frappe.new_doc("Stock Ledger Entry")
				sle.item = item.item
				sle.posting_date = self.posting_date
				sle.warehouse = item.source_warehouse
				sle.actual_qty = -item.qty
				sle.valuation_rate = current_rate
				sle.stock_value = -outgoing_value
				sle.stock_entry = self.name
				sle.insert()


		elif self.purpose == "Transfer":
			for item in self.items:

				result = frappe.db.sql("""select sum(actual_qty), sum(stock_value)
				from `tabStock Ledger Entry` 
				where item = %s and warehouse = %s""", (item.item, item.source_warehouse) )
				old_qty = result[0][0] or 0
				old_value = result[0][1] or 0

				if old_qty < item.qty:
					frappe.throw(f"Not enough stock for transfer")
				
				current_rate = old_value / old_qty

				outgoing_value = item.qty * current_rate
				
				incoming_value = item.qty * current_rate



				sle = frappe.new_doc("Stock Ledger Entry")
				sle.item = item.item
				sle.posting_date = self.posting_date
				sle.warehouse = item.source_warehouse
				sle.actual_qty = -item.qty
				sle.valuation_rate = current_rate
				sle.stock_value = -outgoing_value
				sle.stock_entry = self.name
				sle.insert()

				sle = frappe.new_doc("Stock Ledger Entry")
				sle.item = item.item
				sle.posting_date = self.posting_date
				sle.warehouse = item.target_warehouse
				sle.actual_qty = item.qty
				sle.valuation_rate = current_rate
				sle.stock_value = incoming_value
				sle.stock_entry = self.name
				sle.insert()

	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from inventory_management.inventory_management.doctype.stock_entry_item.stock_entry_item import StockEntryItem

		amended_from: DF.Link | None
		items: DF.Table[StockEntryItem]
		posting_date: DF.Date | None
		from typing import Literal
		purpose: Literal["Receipt", "Consume", "Transfer"]
	# end: auto-generated types

	pass
