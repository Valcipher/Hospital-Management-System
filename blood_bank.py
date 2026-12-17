from base_manager import BaseManager
from validators import blood_group, iso_date, number, text


class BloodBank(BaseManager):
    TABLE, TITLE, PREFIX = "blood_bank", "Blood Bank", "BLD"
    FIELDS = (
        ("donor_name", "Donor", text, None),
        ("blood_group", "Blood", blood_group, None),
        ("units", "Units", number, None),
        ("department_id", "Dept ID", text, "departments"),
        ("donated_on", "Date", iso_date, None),
    )
