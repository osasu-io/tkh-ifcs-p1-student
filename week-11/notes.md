# Week 11 — DFIR, Incident Response, Forensics

## Overview

This week covered Digital Forensics and Incident Response (DFIR) methodology, including evidence collection, timeline reconstruction, and formal incident reporting.

## Key Tools

- `Sysmon` — Windows system activity logging for forensic visibility
- `Suricata` — network IDS for alert generation and traffic analysis
- `journalctl`, `auth.log` — Linux log sources for timeline reconstruction
- `find`, `stat`, `ls -la` — filesystem forensic enumeration

## Concepts

- **Incident Response Lifecycle:** NIST defines six phases: Preparation, Detection, Containment, Eradication, Recovery, and Post-Incident Activity. Each phase has specific deliverables and decision points (NIST, 2012).
- **Chain of Custody:** Forensic evidence must be collected and documented in a way that preserves its integrity and admissibility. Hashing collected files with `sha256sum` verifies that evidence has not been altered.
- **Timeline Reconstruction:** Correlating timestamps across multiple log sources (auth logs, syslog, IDS alerts) allows an analyst to reconstruct the sequence of attacker actions.

## Artifacts

- `Incident_Response_Report.md` — Operation Phantom Pursuit DFIR report

## References

NIST. (2012). *Computer security incident handling guide* (NIST SP 800-61 Rev. 2). National Institute of Standards and Technology.

Cichonski, P., Millar, T., Grance, T., & Scarfone, K. (2012). *Incident handler's handbook*. SANS Institute.
