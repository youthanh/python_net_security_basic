import json
from argparse import ArgumentParser


def send_security_alert(message, *, simulated_status_code=200):
    payload = {
        "msgtype": "text",
        "text": {"content": f"🚨 【網管資安告警】\n{message}"},
    }
    print(f"[模擬] 未發送 HTTP 請求；模擬狀態碼：{simulated_status_code}")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    if simulated_status_code == 200:
        print("安全告警訊息已成功推播至即時通訊群組！")
    else:
        print("告警發送失敗。")


if __name__ == "__main__":
    parser = ArgumentParser(description="Simulate a webhook response.")
    parser.add_argument("case", nargs="?", choices=("pass", "fail"), default="pass")
    case = parser.parse_args().case
    send_security_alert(
        "偵測到核心交換器 192.168.1.1 關閉了 Port Security 檢查！",
        simulated_status_code=200 if case == "pass" else 500,
    )
