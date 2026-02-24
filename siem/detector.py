from collections import defaultdict
from datetime import timedelta

def detect_bruteforce(failed_attempts, threshold, window_minutes):
    suspicious_ips = defaultdict(list)

    for i in range(len(failed_attempts)):
        current_time, current_ip = failed_attempts[i]
        window_limit = current_time + timedelta(minutes=window_minutes)

        count = 0
        for j in range(i, len(failed_attempts)):
            compare_time, compare_ip = failed_attempts[j]

            if compare_ip == current_ip and compare_time <= window_limit:
                count += 1

        if count >= threshold:
            suspicious_ips[current_ip].append(current_time)

    return suspicious_ips