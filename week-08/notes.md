# Week 08 — Hardened Outpost, Defense in Depth

## Overview

This week focused on defensive security architecture, applying the Defense in Depth principle through layered controls including firewall rules, service hardening, and system auditing.

## Key Tools

- `iptables` — stateful packet filtering and egress control
- `ufw` — simplified firewall management
- `systemctl` — service management and attack surface reduction
- Python auditing scripts — automated compliance checking

## Concepts

- **Defense in Depth:** No single security control is sufficient. Layering network controls, host controls, and application controls ensures that a failure at one layer does not result in total compromise (NIST, 2020).
- **Egress Filtering:** Most organizations focus on ingress traffic. Filtering outbound traffic prevents data exfiltration and blocks C2 beacon callbacks even after a host is compromised.
- **System Auditing:** Automated scripts that enumerate running services, open ports, and SUID binaries provide continuous visibility into system state.

## Artifacts

- `HardenedOutpost_SAD.md` — Security Architecture Document
- `sys_auditor.py` — automated system hardening auditor

## References

NIST. (2020). *Security and privacy controls for information systems and organizations* (NIST SP 800-53 Rev. 5). National Institute of Standards and Technology.

Scarfone, K., & Mell, P. (2007). *Guide to intrusion detection and prevention systems* (NIST SP 800-94). National Institute of Standards and Technology.
