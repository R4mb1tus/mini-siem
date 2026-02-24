import json
import logging

logging.basicConfig(
    filename="alerts.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def generate_console_report(suspicious_ips):
    if not suspicious_ips:
        print("No suspicious activity detected.")
        return

    print("\n=== ALERT REPORT ===\n")

    for ip, times in suspicious_ips.items():
        print(f"[ALERT] Possible brute-force detected from {ip}")
        logging.warning(f"Brute-force detected from {ip} at {times[0]}")


def export_json_report(suspicious_ips, output_file="report.json"):
    data = {
        ip: [str(time) for time in times]
        for ip, times in suspicious_ips.items()
    }

    with open(output_file, "w") as f:
        json.dump(data, f, indent=4)