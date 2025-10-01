#!/usr/bin/env python3
"""
Safe synthetic mail log generator for lab use only.
Generates fake mail log lines with headers and basic indicators.
"""
import argparse, json, random, datetime

TEMPLATES = [
    'From: {from_addr}\nTo: {to_addr}\nSubject: {subject}\nDate: {date}\nMessage-ID: <{mid}>\nReceived: from {ip} by mail.example.com\n\n{body}\n---\n',
]

SAMPLE_SUBJECTS = [
    "Invoice attached",
    "Action required: Update your account",
    "Team meeting notes",
    "Delivery notification",
    "URGENT: Password reset"
]

def random_ip():
    return ".".join(str(random.randint(1, 254)) for _ in range(4))

def make_entry(i):
    d = datetime.datetime.utcnow().isoformat() + "Z"
    entry = TEMPLATES[0].format(
        from_addr=f"user{random.randint(1,50)}@attacker.test",
        to_addr=f"employee{random.randint(1,50)}@victim.test",
        subject=random.choice(SAMPLE_SUBJECTS),
        date=d,
        mid=f"{i}.{random.randint(1000,9999)}@example",
        ip=random_ip(),
        body="This is lab-only synthetic mail content."
    )
    return entry

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--count", type=int, default=20)
    p.add_argument("--out", default="sample_data/sample_maillog.txt")
    args = p.parse_args()
    lines = [make_entry(i) for i in range(args.count)]
    with open(args.out, "w") as f:
        f.writelines(lines)
        print(f"Wrote {args.out}")

if __name__ == "__main__":
    main()
