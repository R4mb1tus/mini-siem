import argparse
from siem.parser import parse_logs
from siem.detector import detect_bruteforce
from siem.reporter import generate_console_report, export_json_report


def main():
    parser = argparse.ArgumentParser(description="Python Mini SIEM - Advanced Brute Force Detector")
    parser.add_argument("logfile", help="Path to log file")
    parser.add_argument("--threshold", type=int, default=3)
    parser.add_argument("--window", type=int, default=5)
    parser.add_argument("--export", action="store_true", help="Export report to JSON")

    args = parser.parse_args()

    print("\n=== PYTHON MINI SIEM ===\n")

    failed_attempts = parse_logs(args.logfile)
    suspicious_ips = detect_bruteforce(failed_attempts, args.threshold, args.window)

    generate_console_report(suspicious_ips)

    if args.export:
        export_json_report(suspicious_ips)
        print("\nJSON report exported successfully.")


if __name__ == "__main__":
    main()