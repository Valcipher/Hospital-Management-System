from base_manager import BaseManager
from validators import number, phone, text


class Staff(BaseManager):
    TABLE, TITLE, PREFIX = "staff", "Staff", "STF"
    FIELDS = (
        ("name", "Name", text, None),
        ("role", "Role", text, None),
        ("department_id", "Dept ID", text, "departments"),
        ("phone", "Phone", phone, None),
        ("salary", "Salary", number, None),
    )
