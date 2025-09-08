import time
import re
from collections import defaultdict

LOG_FILE = "/var/log/auth.log"
FAILED_LIMIT = 5
TIME_WINDOW = 60

failed_attempts = defaultdict(list)
FAILED_REGEX = re.compile(r"Failed password for .* from (\d+\.\d+\.\d+\.\d+)")

def monitor_log():
    with open(LOG_FILE, "r") as f:
        f.seek(0, 2)
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.1)
                continue

            match = FAILED_REGEX.search(line)
            if match:
                ip = match.group(1)
                now = time.time()
                failed_attempts[ip].append(now)
                failed_attempts[ip] = [t for t in failed_attempts[ip] if now - t <= TIME_WINDOW]

                if len(failed_attempts[ip]) >= FAILED_LIMIT:
                    print(f"[ALERT] Possible brute force from {ip} "
                          f"({len(failed_attempts[ip])} failed logins in {TIME_WINDOW}s)")
                    failed_attempts[ip] = []

if __name__ == "__main__":
    print(f"Monitoring log file: {LOG_FILE}")
    monitor_log()
