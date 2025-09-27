# Phishing Playbook — Phishing-SOC

## Purpose
Fast, repeatable steps for triage, investigation, containment, and escalation of suspected phishing incidents.

## Triage
1. Validate alert source & ID.
2. Pull raw mail headers & full message from mail server.
3. Check target user context (role, access) and asset ownership.

## Investigation
- Extract Received headers, SPF/DKIM/DMARC results.
- Lookup sending IP reputation and AS info.
- Inspect URLs in sandbox (static analysis + safe dynamic sandbox).
- Extract attachments and hash them; lookup on VirusTotal (lab-safe).

## Containment
- Quarantine message and isolate attachments.
- Block sender IP/domain in monitoring rules.
- Reset credentials if credential theft confirmed.

## Remediation & Lessons
- Notify impacted user(s) and run password resets if necessary.
- Update detection rules with indicators of compromise.
- Post-incident report and metrics (time-to-detect, time-to-remediate).

## Escalation
- High-risk creds/executive users → IR team + exec briefing.
- Legal involvement if data exfiltration suspected.

## Artifacts to collect
- Raw mail log, headers, attachments, hashes, correlation timeline.

