# Run the demos

Run any command from the project directory. Only Python 3 is required.

```bash
python3 demo1/audit_password_encryption.py
python3 demo2/audit_vty_telnet.py
python3 demo3/audit_aaa_settings.py
python3 demo4/audit_unused_ports.py
python3 demo5/security_webhook_alert.py
python3 demo6/generate_security_audit_report.py
```

Append `pass` or `fail` to any demo command to pick a scenario:

```bash
python3 demo1/audit_password_encryption.py fail
```

## Demo 2: VTY Telnet audit

```bash
# All VTY groups allow SSH only.
python3 demo2/audit_vty_telnet.py pass

# A VTY group allows Telnet. This is the default with no argument.
python3 demo2/audit_vty_telnet.py fail

# Some VTY lines are closed; none allow Telnet.
python3 demo2/audit_vty_telnet.py none

# A VTY group has no explicit transport policy; Telnet status is uncertain.
python3 demo2/audit_vty_telnet.py unknown
```

## Demos 4 and 6

Both support `mixed`, their default scenario. In Demo 6, `fail` means both audit
checks fail; the report is still written.
