import sqlite3

from colors import Color
from validators import text


class BaseManager:
    """Shared CRUD logic. Subclasses only describe their table.

    FIELDS: (column, label, validator, referenced_table or None)
    """
    TABLE = TITLE = PREFIX = ""
    FIELDS = ()

    def __init__(self, db):
        self.db = db
        self.create_table()

    @property
    def columns(self):
        return ["id"] + [f[0] for f in self.FIELDS]

    def create_table(self):
        parts = ["id TEXT PRIMARY KEY"]
        for column, _, check, ref in self.FIELDS:
            kind = "INTEGER" if check.__name__ == "number" else "TEXT"
            link = f" REFERENCES {ref}(id)" if ref else ""
            parts.append(f"{column} {kind} NOT NULL{link}")
        self.db.execute(f"CREATE TABLE IF NOT EXISTS {self.TABLE} ({', '.join(parts)})")

    def next_id(self):
        sql = f"SELECT MAX(CAST(SUBSTR(id, ?) AS INTEGER)) FROM {self.TABLE}"
        last = self.db.query(sql, (len(self.PREFIX) + 1,))[0][0] or 0
        return f"{self.PREFIX}{last + 1:03d}"

    def insert(self, values):
        row = [self.next_id(), *values]
        marks = ", ".join("?" * len(row))
        self.db.execute(f"INSERT INTO {self.TABLE} VALUES ({marks})", row)
        return row[0]

    def prompt(self, field, current=None):
        _, label, check, ref = field
        if ref:
            rows = self.db.query(f"SELECT id, name FROM {ref}")
            print(Color.paint("  " + " | ".join(f"{i} {n}" for i, n in rows), Color.MAGENTA))
        hint = f" [{current}]" if current is not None else ""
        while True:
            value = Color.ask(label + hint)
            if not value and current is not None:
                return current
            try:
                if ref:
                    value = text(value).upper()
                    if not self.db.query(f"SELECT 1 FROM {ref} WHERE id = ?", (value,)):
                        raise ValueError("That ID does not exist.")
                    return value
                return check(value)
            except ValueError as err:
                Color.error(err)

    def show(self, where="", params=()):
        headers = ["ID"] + [f[1] for f in self.FIELDS]
        sql = f"SELECT {', '.join(self.columns)} FROM {self.TABLE} {where} ORDER BY id"
        Color.table(headers, self.db.query(sql, params))

    def add(self):
        new_id = self.insert([self.prompt(f) for f in self.FIELDS])
        Color.success(f"Saved with ID {new_id}")

    def search(self):
        term = f"%{Color.ask('Search (ID, name, department ID, etc.)')}%"
        clause = " OR ".join(f"{c} LIKE ?" for c in self.columns)
        self.show(f"WHERE {clause}", [term] * len(self.columns))

    def find(self):
        record_id = Color.ask("Record ID").upper()
        sql = f"SELECT {', '.join(self.columns)} FROM {self.TABLE} WHERE id = ?"
        rows = self.db.query(sql, (record_id,))
        if not rows:
            Color.error("Record not found.")
        return rows[0] if rows else None

    def update(self):
        row = self.find()
        if not row:
            return
        print(Color.paint("Press Enter to keep the current value.", Color.CYAN))
        values = [self.prompt(f, old) for f, old in zip(self.FIELDS, row[1:])]
        sets = ", ".join(f"{c} = ?" for c in self.columns[1:])
        self.db.execute(f"UPDATE {self.TABLE} SET {sets} WHERE id = ?", [*values, row[0]])
        Color.success("Record updated.")

    def delete(self):
        row = self.find()
        if row and Color.ask(f"Delete {row[0]}? (y/n)").lower() == "y":
            try:
                self.db.execute(f"DELETE FROM {self.TABLE} WHERE id = ?", (row[0],))
                Color.success("Record deleted.")
            except sqlite3.IntegrityError:
                Color.error("Cannot delete: other records are linked to it.")

    def menu(self):
        actions = {"1": self.add, "2": self.show, "3": self.search,
                   "4": self.update, "5": self.delete}
        while True:
            Color.banner(self.TITLE.upper())
            print(Color.paint("1.Add  2.View All  3.Search  4.Update  5.Delete  0.Back", Color.CYAN))
            choice = Color.ask("Choice")
            if choice == "0":
                return
            actions.get(choice, lambda: Color.error("Invalid choice."))()
