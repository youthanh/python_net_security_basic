from argparse import ArgumentParser

parser = ArgumentParser(description="Simulate an unused port audit.")
parser.add_argument("case", nargs="?", choices=("pass", "fail", "mixed"), default="mixed")
case = parser.parse_args().case

# Sample records matching the parsed show ip interface brief output.
interfaces = [{"interface": "GigabitEthernet0/0", "status": "up"}]
if case in ("fail", "mixed"):
    interfaces.append({"interface": "GigabitEthernet0/1", "status": "down"})
if case in ("pass", "mixed"):
    interfaces.append({"interface": "GigabitEthernet0/2", "status": "administratively down"})

print("=== 閒置介面安全稽核清單 ===")
for interface in interfaces:
    name = interface["interface"]
    status = interface["status"].lower()
    if status == "administratively down":
        print(f"  [安全] 介面 {name} 已手動關閉。")
    elif status == "down":
        print(f"  💡 [建議] 介面 {name} 目前閒置 (down)，建議進行 shutdown 封鎖。")
