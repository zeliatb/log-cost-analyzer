import csv


def parse_log_file(filepath):
    """Read app.log into a list of dictionaries and count malformed lines."""
    entries = []
    skipped = 0

    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if clean_line == "":
                continue

            try:
                date, time, level, service, message = clean_line.split(" ", 4)
                entry = {
                    "date": date,
                    "time": time,
                    "level": level,
                    "service": service,
                    "message": message
                }
                entries.append(entry)
            except ValueError:
                skipped = skipped + 1

    return entries, skipped


def parse_billing_file(filepath):
    """Read billing.csv into a list of dictionaries."""
    records = []

    with open(filepath, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            record = {
                "team": row["team"].strip(),
                "service": row["service"].strip(),
                "month": row["month"].strip(),
                "cost": float(row["cost"]),
                "budget": float(row["budget"])
            }
            records.append(record)

    return records