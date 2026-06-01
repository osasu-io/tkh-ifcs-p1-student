# Week 02 — Networking, Subnetting, Protocols

## Overview

This week covered TCP/IP networking fundamentals, manual network interface configuration, subnet mathematics, and protocol-level analysis.

## Key Commands

- `ip link`, `ip addr`, `ip route` — interface and routing management
- `ipcalc` — subnet calculation
- `traceroute`, `ping` — connectivity diagnostics
- `ss -tuln`, `dig`, `curl -I` — protocol and port interrogation

## Concepts

- **OSI Model:** Network troubleshooting requires understanding which layer a problem lives on. Layer 1 (physical), Layer 3 (routing), and Layer 7 (application) failures each require different diagnostic approaches (Forouzan, 2012).
- **Subnetting:** CIDR notation defines both the network address and the host range. An incorrect subnet mask can isolate a host mathematically even when the wire is functional.
- **DNS Poisoning:** Malicious entries in `/etc/hosts` can silently redirect traffic. Analysts must inspect local resolution before assuming a network fault.

## Artifacts

- `network_audit.txt` — interface and routing audit output
- `network_backup.txt` — network configuration backup

## References

Forouzan, B. A. (2012). *Data communications and networking* (5th ed.). McGraw-Hill.

Stevens, W. R. (1994). *TCP/IP illustrated, volume 1: The protocols*. Addison-Wesley.
