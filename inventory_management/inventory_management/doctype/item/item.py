# Copyright (c) 2026, vibhuti and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Item(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		category: DF.Literal["Tv", "Fridge", "AC", "Mobile"]
		description: DF.TextEditor | None
		item_code: DF.Data
		item_name: DF.Data
	# end: auto-generated types

	pass
