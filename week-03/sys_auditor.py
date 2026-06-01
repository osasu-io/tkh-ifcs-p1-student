import os

output = os.popen("df -h").read()

with open("/var/log/sys_audit.log", "w") as f:
    f.write(output)

print("Audit complete. Results written to /var/log/sys_audit.log")
