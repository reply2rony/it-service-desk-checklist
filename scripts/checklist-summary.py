"""
Starter learning template: summarise the service desk checklist CSV.
Sample / demo only — test before any real use.
"""
import csv, collections, pathlib

path = pathlib.Path(__file__).resolve().parent.parent / "it-service-desk-checklist.csv"
rows = list(csv.DictReader(open(path, newline="")))
print(f"Total checklist items: {len(rows)}")
for cat, n in collections.Counter(r["category"] for r in rows).most_common():
    print(f"{cat}: {n}")
for st, n in collections.Counter(r["status"] for r in rows).most_common():
    print(f"Status {st}: {n}")
