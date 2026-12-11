import re
from argparse import ArgumentParser

parser = ArgumentParser(description="Simulate a VTY Telnet audit.")
parser.add_argument("case", nargs="?", choices=("pass", "fail", "none", "unknown"), default="fail")
case = parser.parse_args().case

# Sample output from show running-config | section line vty.
last_vty_setting = {
    "pass": "transport input ssh",
    "fail": "transport input all",
    "none": "transport input none",
    "unknown": "login local",
}[case]
output = f"""line vty 0 4
 transport input ssh
line vty 5 15
 {last_vty_setting}
"""

blocks = re.split(r"(?m)^line vty[ \t]+[^\n]+", output)[1:]
allowed = [["transport input ssh"], ["transport input none"]]
policies = [
    [" ".join(line.split()) for line in block.splitlines() if line.split()[:2] == ["transport", "input"]]
    for block in blocks
]
telnet_disabled = bool(policies) and all(policy in allowed for policy in policies)
if policies and all(policy == ["transport input ssh"] for policy in policies):
    print("✅ [安全] VTY 遠端線路僅允許 SSH 登入。")
elif any(
    {"all", "telnet"}.intersection(command.split()[2:])
    for policy in policies
    for command in policy
):
    print("🚨 [嚴重資安漏洞] VTY 線路允許 Telnet 登入，請立即修正！")
elif telnet_disabled:
    print("✅ [安全] VTY 遠端線路不允許 Telnet 登入。")
else:
    print("⚠️ [資安警告] 無法確認所有 VTY 線路皆已停用 Telnet。")
