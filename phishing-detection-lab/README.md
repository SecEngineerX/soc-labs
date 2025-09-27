# Phishing-SOC
Elite phishing detection & response lab demonstrating SOC playbooks, detection scripts, and correlation.  
**Skills:** SOC triage, log parsing, alert correlation, incident response, threat hunting.

Demonstrates hands-on SOC analyst skills suitable for recruiters and IR teams.

## Quick links
- Playbook: playbooks/Phishing-Playbook.md
- Ethics: ETHICS.md
- Repo demo: https://github.com/SecEngineerX/GhostSecLabs

## Summary
This lab contains synthetic mailbox logs, parsing and correlation scripts, and an IR playbook for phishing investigation. All artifacts are for **educational and defensive** use only.

## How to run (dev)
1. Create venv: `python3 -m venv .venv && source .venv/bin/activate`
2. Install dev deps: `pip install -r requirements.txt` (if present)
3. Generate sample logs: `python scripts/generate_mail.py --count 50 --out sample_data/sample_maillog.txt`
4. Parse logs: `python scripts/parse_mail_log.py sample_data/sample_maillog.txt`
5. Correlate alerts: `python scripts/correlate_alerts.py sample_data/reported_emails.json`

## Contributing / License
See ETHICS.md for acceptable use. Licensed for educational use.
