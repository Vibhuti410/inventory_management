# Copyright (c) 2026, vibhuti and contributors
# For license information, please see license.txt

# import frappe
from frappe.utils.nestedset import NestedSet


class TestTree(NestedSet):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		address: DF.SmallText | None
		is_active: DF.Check
		is_group: DF.Check
		lft: DF.Int
		old_parent: DF.Link | None
		parent_test_tree: DF.Link | None
		rgt: DF.Int
		warehouse_name: DF.Data
	# end: auto-generated types

	pass
