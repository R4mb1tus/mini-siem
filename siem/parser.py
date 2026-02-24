import re
from datetime import datetime

def parse_logs(file_path):
    failed_attempts = []

    with open(file_path, "r") as file:
        for line in file:
            if "FAILED LOGIN" in line:
                timestamp_match = re.search(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", line)
                ip_match = re.search(r"\d+\.\d+\.\d+\.\d+", line)

                if timestamp_match and ip_match:
                    timestamp = datetime.strptime(timestamp_match.group(), "%Y-%m-%d %H:%M:%S")
                    ip = ip_match.group()
                    failed_attempts.append((timestamp, ip))

    return failed_attempts