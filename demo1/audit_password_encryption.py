from argparse import ArgumentParser

parser = ArgumentParser(description="Simulate a password encryption audit.")
parser.add_argument("case", nargs="?", choices=("pass", "fail"), default="pass")
case = parser.parse_args().case

# Sample output from show running-config | include password-encryption.
output = "service password-encryption" if case == "pass" else "no service password-encryption"
enabled = any(line.strip() == "service password-encryption" for line in output.splitlines())
if enabled:
    print("✅ [安全] 此設備已啟用密碼加密保護。")
else:
    print("⚠️ [資安警告] 此設備未啟用 service password-encryption！密碼可能以明文外洩。")
