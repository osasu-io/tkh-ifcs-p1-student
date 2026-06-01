# Week 06 — OSI Troubleshooting, Network Diagnostics

## Overview

This week applied the OSI model as a diagnostic framework for systematic network fault isolation, working layer by layer from physical connectivity through application behavior.

## Key Commands

- `ip link show` — Layer 1/2 interface state
- `ip addr`, `ip route` — Layer 3 addressing and routing
- `ss -tuln`, `netstat` — Layer 4 port and socket state
- `curl`, `dig`, `nslookup` — Layer 7 application diagnostics

## Concepts

- **OSI as a Troubleshooting Framework:** Starting at Layer 1 and working upward prevents wasted effort. A Layer 3 routing fix is pointless if the interface is down at Layer 2 (Forouzan, 2012).
- **Systematic Isolation:** Each layer has specific diagnostic tools and failure modes. Disciplined layer-by-layer elimination is the methodology used by both network engineers and incident responders.

## Artifacts

- `readiness_check.log` — environment diagnostic and OSI layer verification log

## References

Forouzan, B. A. (2012). *Data communications and networking* (5th ed.). McGraw-Hill.

Tanenbaum, A. S., & Wetherall, D. J. (2011). *Computer networks* (5th ed.). Pearson.
