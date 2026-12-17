from datetime import date

BLOOD_GROUPS = ("A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-")


def text(value):
    if not value:
        raise ValueError("This field cannot be empty.")
    return value


def number(value):
    if not value.isdecimal():
        raise ValueError("Enter a whole number (0 or more).")
    return int(value)


def phone(value):
    if not (value.isdecimal() and len(value) == 10):
        raise ValueError("Phone must be exactly 10 digits.")
    return value


def blood_group(value):
    if value.upper() not in BLOOD_GROUPS:
        raise ValueError(f"Choose from: {', '.join(BLOOD_GROUPS)}")
    return value.upper()


def iso_date(value):
    try:
        return date.fromisoformat(value).isoformat()
    except ValueError:
        raise ValueError("Use the date format YYYY-MM-DD.") from None
