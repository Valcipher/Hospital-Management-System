from base_manager import BaseManager
from validators import blood_group, number, phone, text


class Patient(BaseManager):
    TABLE, TITLE, PREFIX = "patients", "Patients", "PAT"
    FIELDS = (
        ("name", "Name", text, None),
        ("age", "Age", number, None),
        ("gender", "Gender", text, None),
        ("blood_group", "Blood", blood_group, None),
        ("department_id", "Dept ID", text, "departments"),
        ("doctor_id", "Doctor ID", text, "doctors"),
        ("phone", "Phone", phone, None),
    )
