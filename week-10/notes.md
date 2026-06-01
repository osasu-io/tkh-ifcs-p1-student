# Week 10 — Penetration Testing, Privilege Escalation, Pivoting

## Overview

This week covered offensive security techniques including exploitation with Metasploit, privilege escalation via GTFOBins, credential attacks, and network pivoting through compromised hosts.

## Key Tools

- `Metasploit Framework` — exploitation and post-exploitation
- `GTFOBins` — privilege escalation via misconfigured binaries
- `proxychains4` — traffic routing through SOCKS proxy for pivoting
- `Hydra` — credential brute-forcing

## Concepts

- **Privilege Escalation:** After initial access, attackers seek to elevate from a low-privilege user to root. SUID binaries, sudo misconfigurations, and cron jobs are common escalation paths (Offensive Security, 2022).
- **Pivoting:** A compromised host on an internal network can be used as a relay to reach otherwise inaccessible network segments. SOCKS proxies route attacker traffic through the pivot host transparently.
- **Post-Exploitation:** Persistence mechanisms (cron jobs, startup scripts) allow an attacker to maintain access after a reboot or credential rotation.

## Artifacts

- `Deep_Pivot_Report.md` — Operation Deep Pivot penetration test report

## References

Offensive Security. (2022). *Penetration testing with Kali Linux*. Offensive Security.

Kennedy, D., O'Gorman, J., Kearns, D., & Aharoni, M. (2011). *Metasploit: The penetration tester's guide*. No Starch Press.
