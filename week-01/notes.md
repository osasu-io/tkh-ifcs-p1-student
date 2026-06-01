# Week 01 — Terminal, Permissions, Stream Editing, Git

## Overview

This week introduced the Linux command-line environment, file system navigation, permission management, and log analysis using text processing tools.

## Key Commands

- `ls`, `cd`, `pwd`, `mkdir`, `cat`, `find` — filesystem navigation
- `chmod`, `chown`, `ls -la` — permission management
- `grep`, `awk`, `sed`, `sort`, `uniq` — text processing pipeline
- `git init`, `git add`, `git commit`, `git push` — version control

## Concepts

- **Filesystem Hierarchy Standard (FHS):** Linux organizes files into a standardized directory tree rooted at `/`. Understanding this is foundational for both administration and forensics (Nemeth et al., 2017).
- **Principle of Least Privilege:** Users and processes should have only the minimum permissions required. Misconfigured permissions are one of the most common attack vectors in Linux environments (NIST, 2022).
- **Log Analysis:** Security analysts use pipeline chaining (`grep | awk | sort | uniq`) to extract attacker IPs and patterns from large log files without specialized tools.

## Artifacts

- `discovery.txt` — filesystem reconnaissance output
- `harden.sh` — automated hardening script
- `threat_ips.txt` — extracted attacker IPs from access logs
- `final_threat_report.txt` — TLAB 01 Operation Clean Sweep report

## References

Nemeth, E., Snyder, G., Hein, T. R., Whaley, B., & Mackin, D. (2017). *UNIX and Linux system administration handbook* (5th ed.). Addison-Wesley.

NIST. (2022). *NICE Cybersecurity Workforce Framework* (NIST SP 800-181r1). National Institute of Standards and Technology.
