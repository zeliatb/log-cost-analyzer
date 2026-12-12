import csv
import json


def summarize_logs(log_entries):
    """Count ERROR and WARNING entries for each service."""
    service_counts = {}

    for entry in log_entries:
        service = entry["service"]
        level = entry["level"]

        if service not in service_counts:
            service_counts[service] = {"ERROR": 0, "WARNING": 0}

        if level == "ERROR":
            service_counts[service]["ERROR"] = service_counts[service]["ERROR"] + 1
        elif level == "WARNING":
            service_counts[service]["WARNING"] = service_counts[service]["WARNING"] + 1

    # Convert dictionary into rows for the table
    rows = []
    for service in service_counts:
        rows.append([
            service,
            service_counts[service]["ERROR"],
            service_counts[service]["WARNING"]
        ])

    return rows


def summarize_billing(billing_records):
    """Total cost and budget per team and flag over-budget teams."""
    team_totals = {}

    for record in billing_records:
        team = record["team"]

        if team not in team_totals:
            team_totals[team] = {"cost": 0.0, "budget": 0.0}

        team_totals[team]["cost"] = team_totals[team]["cost"] + record["cost"]
        team_totals[team]["budget"] = team_totals[team]["budget"] + record["budget"]

    # Convert dictionary into rows for the table
    rows = []
    for team in team_totals:
        total_cost = round(team_totals[team]["cost"], 2)
        total_budget = round(team_totals[team]["budget"], 2)

        if total_cost > total_budget:
            over_budget = "Yes"
        else:
            over_budget = "No"

        rows.append([
            team,
            f"{total_cost:.2f}",
            f"{total_budget:.2f}",
            over_budget
        ])

    return rows


def save_reports(service_rows, billing_rows, skipped_count):
    """Write report.json and report.csv."""
    # 1. Save report.json
    report_data = {
        "services": [],
        "teams": [],
        "malformed_log_lines_skipped": skipped_count
    }

    for row in service_rows:
        report_data["services"].append({
            "service": row[0],
            "error": row[1],
            "warning": row[2]
        })

    for row in billing_rows:
        report_data["teams"].append({
            "team": row[0],
            "total_cost": float(row[1]),
            "total_budget": float(row[2]),
            "over_budget": row[3]
        })

    with open("report.json", "w", encoding="utf-8") as json_file:
        json.dump(report_data, json_file, indent=2)

    # 2. Save report.csv (team billing summary)
    with open("report.csv", "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Team", "Total cost", "Total budget", "Over budget?"])
        for row in billing_rows:
            writer.writerow(row)
            

def find_busiest_minute(log_entries):
    """Stretch goal: Find the minute (YYYY-MM-DD HH:MM) with the most log events."""
    minute_counts = {}

    for entry in log_entries:
        # Slice the first 5 characters of time ("09:01:01" -> "09:01")
        minute_key = entry["date"] + " " + entry["time"][:5]

        if minute_key not in minute_counts:
            minute_counts[minute_key] = 0
        minute_counts[minute_key] = minute_counts[minute_key] + 1

    busiest_minute = ""
    highest_count = 0

    for minute in minute_counts:
        if minute_counts[minute] > highest_count:
            highest_count = minute_counts[minute]
            busiest_minute = minute

    return busiest_minute, highest_count