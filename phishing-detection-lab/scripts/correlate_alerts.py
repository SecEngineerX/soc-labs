#!/usr/bin/env python3
"""
Simple correlation: mark senders whose IP appears > threshold or subject patterns.
Reads parsed JSON (from parse_mail_log.py) or reported_emails.json and outputs findings.
"""
import sys, json
from collections import Counter

def main(path, threshold=2):
    with open(path) as f:
        data = json.load(f)
    ips = Counter([d.get('source_ip') for d in data if d.get('source_ip')])
    suspicious = [ip for ip,count in ips.items() if count >= threshold]
    findings = {"suspicious_ips": suspicious, "counts": ips}
    print(json.dumps(findings, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: correlate_alerts.py <parsed_json>")
        sys.exit(1)
    main(sys.argv[1])
