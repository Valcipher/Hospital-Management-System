from base_manager import BaseManager
from validators import iso_date, text


class MedicalRecord(BaseManager):
    TABLE, TITLE, PREFIX = "medical_records", "Medical Records", "MED"
    FIELDS = (
        ("patient_id", "Patient ID", text, "patients"),
        ("doctor_id", "Doctor ID", text, "doctors"),
        ("department_id", "Dept ID", text, "departments"),
        ("diagnosis", "Diagnosis", text, None),
        ("medicine", "Medicine", text, None),
        ("visit_date", "Date", iso_date, None),
    )
