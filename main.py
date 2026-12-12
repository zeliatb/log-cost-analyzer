import sys
from tabulate import tabulate
from parsers import parse_log_file, parse_billing_file
from report import summarize_logs, summarize_billing, save_reports, find_busiest_minute


if len(sys.argv) != 3:
    print("Usage: python main.py <log_file> <billing_file>")
    sys.exit(1)

log_path = sys.argv[1]
billing_path = sys.argv[2]

try:
    log_entries, skipped_count = parse_log_file(log_path)
    billing_records = parse_billing_file(billing_path)
except FileNotFoundError as error:
    print(f"Error: File not found - {error.filename}")
    sys.exit(1)

service_rows = summarize_logs(log_entries)
billing_rows = summarize_billing(billing_records)

print("\nLog Summary:")
print(tabulate(service_rows, headers=["Service", "ERROR", "WARNING"], tablefmt="simple"))

print("\nBilling Summary:")
print(tabulate(billing_rows, headers=["Team", "Total cost", "Total budget", "Over budget?"], tablefmt="simple"))

print(f"\nMalformed log lines skipped: {skipped_count}")

busiest_minute, event_count = find_busiest_minute(log_entries)
print(f"Busiest minute: {busiest_minute} ({event_count} events)")

save_reports(service_rows, billing_rows, skipped_count)
print("Reports saved to report.json and report.csv")