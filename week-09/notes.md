# Week 09 — OSINT, Passive Reconnaissance, Threat Profiling

## Overview

This week covered open-source intelligence gathering techniques using passive reconnaissance tools to build a threat profile without directly interacting with the target.

## Key Tools

- `Sublist3r` — subdomain enumeration via passive sources
- `BuiltWith` — technology stack fingerprinting
- `Shodan` — internet-wide device and service indexing
- `whois`, `dig` — domain registration and DNS enumeration

## Concepts

- **Passive vs. Active Reconnaissance:** Passive recon gathers intelligence without sending packets to the target, reducing detection risk. Active recon (Nmap scans) touches the target directly and may trigger alerts (Engebretson, 2013).
- **Attack Surface Mapping:** Subdomains, exposed services, and technology stacks identified through OSINT inform later exploitation phases. A single exposed admin panel can be the entry point for a full compromise.
- **Threat Intelligence:** OSINT techniques are used defensively to understand what attackers can learn about an organization before they attack.

## Artifacts

- `ThreatProfile_CloudNano.md` — passive OSINT threat profile for target organization

## References

Engebretson, P. (2013). *The basics of hacking and penetration testing* (2nd ed.). Syngress.

Shodan. (2023). *Shodan search engine for internet-connected devices*. https://www.shodan.io
