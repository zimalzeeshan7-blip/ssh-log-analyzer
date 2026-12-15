import re

counts = {}

with open("auth.log", "r") as f:
    for line in f:
        if "Failed password" in line:
            match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)
            if match:
                ip = match.group(1)
                counts[ip] = counts.get(ip, 0) + 1

import csv

THRESHOLD = 3

with open("results.csv", "w", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["ip", "failed_logins", "status"])

    for ip, total in counts.items():
        if total >= THRESHOLD:
            status = "ALERT"
            print("ALERT: possible brute force from", ip, "-", total, "failed logins")
        else:
            status = "normal"
            print(ip, total)
        writer.writerow([ip, total, status])
        