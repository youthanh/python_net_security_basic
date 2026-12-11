from argparse import ArgumentParser

parser = ArgumentParser(description="Simulate an AAA audit.")
parser.add_argument("case", nargs="?", choices=("pass", "fail"), default="fail")
case = parser.parse_args().case

# Sample output from show running-config | include aaa new-model.
output = "aaa new-model" if case == "pass" else "no aaa new-model"
enabled = any(line.strip() == "aaa new-model" for line in output.splitlines())
if enabled:
    print("✅ [合規] 設備已啟用 AAA 模型。")
else:
    print("⚠️ [注意] 設備未啟用 AAA，目前依賴本機帳號驗證。")
