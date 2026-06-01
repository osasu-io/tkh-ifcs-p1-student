# Week 05 — Nmap, Perimeter Assessment, Recon

## Overview

This week introduced active reconnaissance using Nmap, service enumeration, and perimeter security assessment methodology.

## Key Commands

- `nmap -sV` — service version detection
- `nmap -sC` — default script scan
- `nmap -p-` — full port range scan
- `nmap -O` — OS fingerprinting

## Concepts

- **Reconnaissance:** The first phase of any penetration test involves mapping the attack surface. Nmap identifies open ports, running services, and software versions that may contain known vulnerabilities (Lyon, 2009).
- **Attack Surface:** Every open port is a potential entry point. Reducing the attack surface means closing unnecessary services and enforcing firewall rules at the perimeter.
- **CVE Correlation:** Service version information returned by Nmap can be cross-referenced against the CVE database to identify known exploits applicable to the target.

## Artifacts

- `Perimeter_Assessment.md` — Operation Shadow Map perimeter assessment report

## References

Lyon, G. (2009). *Nmap network scanning: The official Nmap project guide to network discovery and security scanning*. Insecure.com LLC.

MITRE. (2023). *Common vulnerabilities and exposures*. https://cve.mitre.org
