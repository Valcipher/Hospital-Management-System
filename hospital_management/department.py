from base_manager import BaseManager
from validators import number, text


class Department(BaseManager):
    TABLE, TITLE, PREFIX = "departments", "Departments", "DEP"
    FIELDS = (
        ("name", "Name", text, None),
        ("floor", "Floor", number, None),
    )
