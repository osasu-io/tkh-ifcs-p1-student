# Week 04 — Virtualization, Docker, Container Security

## Overview

This week covered containerization with Docker, multi-container orchestration with Docker Compose, network segmentation between containers, and container security auditing.

## Key Commands

- `docker build`, `docker run`, `docker ps`, `docker exec` — container lifecycle
- `docker-compose up`, `docker-compose down` — orchestration
- `docker network ls`, `docker inspect` — network inspection

## Concepts

- **Containerization vs. Virtualization:** Containers share the host kernel but isolate processes via namespaces and cgroups. This makes them lightweight but means a kernel vulnerability can affect all containers on a host (Turnbull, 2014).
- **Network Segmentation:** Docker Compose allows containers to be placed on separate virtual networks, limiting lateral movement if one container is compromised.
- **Security Auditing:** Containers should be audited for exposed ports, privilege escalation paths, and volume mounts that could expose host filesystem data.

## Artifacts

- `docker-compose.yml` — multi-container deployment configuration
- `hyperstack_audit.json` — container security audit output
- `mission_brief.txt` — lab scenario documentation

## References

Turnbull, J. (2014). *The Docker book: Containerization is the new virtualization*. James Turnbull.

NIST. (2017). *Application container security guide* (NIST SP 800-190). National Institute of Standards and Technology.
