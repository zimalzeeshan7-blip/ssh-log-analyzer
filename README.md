# SSH LOG ANALYZER

## WHAT IT DOES
Reads a Linux auth log, counts failed SSH logins per IP and flags IPs that look like brute force attempts. Saves the results to a CSV report

## HOW TO RUN
1. Put your log file in the same folder and name it auth.log
2. Run analyzer.py
3. Open results.csv to see the report

## EXAMPLE OUTPUT
ip,failed_logins,status
192.168.1.50,3,ALERT
203.0.113.9,1,normal

## LIMITATIONS
- Only checks SSH failed passwords
- No time window, it counts all failures in the file
- Tested on a small sample log
