#!/usr/bin/env python3
"""
Parse the synthetic mail log and extract minimal structured fields.
Outputs JSON lines with extracted fields for downstream correlation.
"""
import sys, json, re

def parse_raw(raw):
    # Very lightweight parsing for lab logs
    d = {}
    m = re.search(r'From:\s*(.+)', raw)
    if m: d['from'] = m.group(1).strip()
    m = re.search(r'To:\s*(.+)', raw)
    if m: d['to'] = m.group(1).strip()
    m = re.search(r'Subject:\s*(.+)', raw)
    if m: d['subject'] = m.group(1).strip()
    m = re.search(r'Date:\s*(.+)', raw)
    if m: d['date'] = m.group(1).strip()
    m = re.search(r'Received: from\s*([0-9\.]+)', raw)
    if m: d['source_ip'] = m.group(1).strip()
    return d

def main(path):
    with open(path) as f:
        content = f.read().split('---\n')
    out = []
    for chunk in content:
        chunk = chunk.strip()
        if not chunk: continue
        parsed = parse_raw(chunk)
        out.append(parsed)
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: parse_mail_log.py <maillog>")
        sys.exit(1)
    main(sys.argv[1])
