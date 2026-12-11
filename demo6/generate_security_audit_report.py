import json
import re
from argparse import ArgumentParser
from datetime import datetime
from pathlib import Path

parser = ArgumentParser(description="Generate a simulated security audit report.")
parser.add_argument("case", nargs="?", choices=("pass", "fail", "mixed"), default="mixed")
case = parser.parse_args().case

# Sample output from show running-config | include password-encryption.
password_output = "no service password-encryption" if case == "fail" else "service password-encryption"
password_encryption = any(
    line.strip() == "service password-encryption" for line in password_output.splitlines()
)

# Sample output from show running-config | section line vty.
last_vty_protocol = "ssh" if case == "pass" else "all"
output = f"""line vty 0 4
 transport input ssh
line vty 5 15
 transport input {last_vty_protocol}
"""

blocks = re.split(r"(?m)^line vty[ \t]+[^\n]+", output)[1:]
allowed = [["transport input ssh"], ["transport input none"]]
policies = [
    [" ".join(line.split()) for line in block.splitlines() if line.split()[:2] == ["transport", "input"]]
    for block in blocks
]
telnet_disabled = bool(policies) and all(policy in allowed for policy in policies)

report = {
    "device_ip": "192.0.2.1",
    "simulated": True,
    "audit_time": datetime.now().astimezone().isoformat(timespec="seconds"),
    "checks": {
        "password_encryption": password_encryption,
        "telnet_disabled": telnet_disabled,
    },
}

report_path = Path(f"security_audit_{report['device_ip']}.json")
report_path.write_text(json.dumps(report, indent=4) + "\n", encoding="utf-8")
print(f"[模擬] password_encryption={password_encryption}, telnet_disabled={telnet_disabled}")
print(f"資安合規 JSON 稽核報告已產出：{report_path}")
