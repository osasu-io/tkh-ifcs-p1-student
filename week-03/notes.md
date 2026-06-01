# Week 03 — Python Scripting

## Overview

This week introduced Python as a security automation tool, covering socket programming, file I/O, log parsing, and OS interaction via subprocess.

## Key Concepts

- **Socket Programming:** Python's `socket` module allows raw TCP connection attempts. A port scanner built from sockets replicates core Nmap behavior, making the underlying mechanics visible (Seitz, 2015).
- **File I/O:** Security scripts read logs and write reports using `with open()` and `try/except` blocks to handle errors gracefully without crashing.
- **Subprocess Module:** `subprocess.run()` allows Python scripts to execute system commands and capture their output, enabling automated system auditing.

## Artifacts

- `port_check.py` — Python port scanner using raw sockets
- `sys_auditor.py` — automated process and system auditor

## References

Seitz, J. (2015). *Black hat Python: Python programming for hackers and pentesters*. No Starch Press.

Python Software Foundation. (2023). *The Python standard library*. https://docs.python.org/3/library/
