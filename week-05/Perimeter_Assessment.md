# TITANCORP: PERIMETER ASSESSMENT REPORT
**Operator:** **Target Subnet:** 172.88.0.0/24

## PHASE 1: ACTIVE ENUMERATION (NMAP)
*(List the live IPs discovered and their running services/versions)*
* **Host 1 (172.88.0.10):** HTTP — nginx 1.14.2
* **Host 2 (172.88.0.15):** Cache Server — no open ports detected (Redis/Memcached)
* **Host 3 (172.88.0.20):** HTTP — Apache httpd 2.4.67 (Unix)

## PHASE 2: VULNERABILITY AUDIT (NIKTO)
*(Run Nikto against the TWO web servers discovered above. List one major finding for each.)*
* **Web Server 1 Finding:** Missing X-Frame-Options header — application is vulnerable to clickjacking attacks
* **Web Server 2 Finding:** HTTP TRACE method is active (OSVDB-877) — host is vulnerable to Cross-Site Tracing (XST), enabling session credential theft

## PHASE 3: RISK TRIAGE
*(Review your findings. Identify the SINGLE highest-risk vulnerability across the entire DMZ. Justify why it is the top priority using the Likelihood x Impact formula.)*

* **Top Priority Remediation:** Outdated nginx 1.14.2 on 172.88.0.10
* **Justification:** nginx 1.14.2 is end-of-life with known unpatched CVEs (high likelihood) on an internet-facing host where exploitation could mean full compromise and DMZ lateral movement (critical impact) — Risk = High × Critical.
