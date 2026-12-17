import sqlite3

from blood_bank import BloodBank
from colors import Color
from database import Database
from department import Department
from doctor import Doctor
from medical_record import MedicalRecord
from patient import Patient
from staff import Staff


class HospitalSystem:
    """Main application: wires the modules together and runs the menu."""

    def __init__(self):
        self.db = Database()
        # Order matters: referenced tables are created first.
        classes = (Department, Doctor, Staff, Patient, MedicalRecord, BloodBank)
        self.modules = [c(self.db) for c in classes]
        self.seed()

    def seed(self):
        """Insert sample data into an empty database."""
        dep, doc, stf, pat, med, bld = self.modules
        if self.db.query("SELECT 1 FROM departments"):
            return
        for row in (("Cardiology", 2), ("Neurology", 3), ("Pathology", 1)):
            dep.insert(row)
        doc.insert(("Dr. Asha Rao", "Cardiologist", "DEP001", "9000000001"))
        doc.insert(("Dr. Vikram Shah", "Neurologist", "DEP002", "9000000002"))
        stf.insert(("Neha Patil", "Nurse", "DEP001", "9000000003", 35000))
        pat.insert(("Rahul Joshi", 45, "Male", "B+", "DEP001", "DOC001", "9000000004"))
        med.insert(("PAT001", "DOC001", "DEP001", "Hypertension", "Amlodipine", "2026-12-01"))
        bld.insert(("Sneha Kulkarni", "O+", 2, "DEP003", "2026-12-05"))
        bld.insert(("Amit Deshmukh", "B+", 1, "DEP003", "2026-12-10"))

    def dashboard(self):
        Color.banner("DASHBOARD")
        counts = [(m.TITLE, self.db.query(f"SELECT COUNT(*) FROM {m.TABLE}")[0][0])
                  for m in self.modules]
        Color.table(["Module", "Records"], counts)
        print(Color.paint("Blood stock", Color.RED))
        Color.table(["Blood Group", "Units"], self.db.query(
            "SELECT blood_group, SUM(units) FROM blood_bank GROUP BY blood_group"))

    def run(self):
        try:
            while True:
                Color.banner("🏥 HOSPITAL MANAGEMENT SYSTEM")
                for number, module in enumerate(self.modules, 1):
                    print(Color.paint(f"  {number}. {module.TITLE}", Color.CYAN))
                print(Color.paint("  7. Dashboard", Color.MAGENTA))
                print(Color.paint("  0. Exit", Color.RED))
                choice = Color.ask("Choice")
                if choice == "0":
                    break
                try:
                    if choice == "7":
                        self.dashboard()
                    elif choice in ("1", "2", "3", "4", "5", "6"):
                        self.modules[int(choice) - 1].menu()
                    else:
                        Color.error("Invalid choice.")
                except sqlite3.Error as err:
                    Color.error(f"Database error: {err}")
        except (KeyboardInterrupt, EOFError):
            print()
        finally:
            self.db.close()
            Color.success("Goodbye!")
