"""Local-only in-memory synthetic database; no network or secrets."""
import sqlite3

with sqlite3.connect(":memory:") as db:
    db.execute("CREATE TABLE assets (name TEXT, classification TEXT, note TEXT)")
    db.executemany("INSERT INTO assets VALUES (?, ?, ?)", [
        ("O'Neil collection", "restricted", "Fictional raw-media asset"),
        ("Public catalog", "public", "Approved derivative"),
    ])
    def lookup(name):
        return db.execute("SELECT name, classification FROM assets WHERE name = ?", (name,)).fetchall()
    match = lookup("O'Neil collection")
    missing = lookup("Unknown collection")
    print("Matching:", match)
    print("Unknown:", missing)
    assert match == [("O'Neil collection", "restricted")]
    assert missing == []
    print("Both local checks passed.")
