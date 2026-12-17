from base_manager import BaseManager
from validators import phone, text


class Doctor(BaseManager):
    TABLE, TITLE, PREFIX = "doctors", "Doctors", "DOC"
    FIELDS = (
        ("name", "Name", text, None),
        ("specialization", "Specialization", text, None),
        ("department_id", "Dept ID", text, "departments"),
        ("phone", "Phone", phone, None),
    )
