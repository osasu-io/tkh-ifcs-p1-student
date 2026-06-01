# TITAN SMALL BUSINESS SERVICES: SECURITY ARCHITECTURE DOCUMENT (SAD)
**Operator:** [Your Name]
**Date:** [Date]

## 1. Perimeter Hardening (UFW & SSH)
* **SSH Status:** Disabled root login and password authentication in /etc/ssh/sshd_config. Key-based authication only.
* **Firewall Logic:**  Default deny all incoming. Explicitly allowed port 22 (SSH) and port 8080. All other ports blocked.

## 2. The Automated Auditor (Python)
* **Script Logic:** 

import os
output = os.popen("df -h").read()
with open("/var/log/sys_audit.log", "w") as f:
    f.write(output)
print("Audit complete. Results written to /var/log/sys_audit.log")

* **Telemetry Path:** `/var/log/sys_audit.log`

## 3. Containerized App (Docker)
* **Network Isolation:** Redis (db) container is deployed exclusively on an internal backend network with internal: true, making it unreachable from the host machine or internet. 
Nginx (wiki) sits on the frontend network exposed only on port 8080.
* **Stack Health:**
NAME                          IMAGE   STATUS        PORTS
s18-hardened-outpost-db-1     redis   Up            6379/tcp
s18-hardened-outpost-wiki-1   nginx   Up            0.0.0.0:8080->80/tcp

## 4. Executive Summary
The Hardened Outpost deploys a defense-in-depth security model for Titan Small Business Services. SSH is locked to key-based authentication only, 
and the UFW firewall enforces a default-deny policy exposing only essential ports. 
The containerized stack isolates the backend database on an internal network, ensuring it remains unreachable from the public internet even if the frontend is compromised.
