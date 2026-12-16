# 🔎 Microsoft Defender XDR | Threat Hunting Library

[![Focus](https://img.shields.io/badge/Focus-Defensive%20Threat%20Hunting-0078D4)](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)
![Language](https://img.shields.io/badge/Language-KQL-2878A9)
![Status](https://img.shields.io/badge/Status-Lab%20examples-8A5A00)

A practical, **original** set of Microsoft Defender XDR advanced hunting queries,
organised around real investigation hypotheses and accompanied by triage guidance.
Created as a public cybersecurity learning and portfolio resource by **Mark Hawkins**.

> **Validation statement:** These are defensive lab examples prepared against
> published Microsoft schemas. They have **not** been executed or performance-
> tested in a live Microsoft Defender tenant. Validate required telemetry,
> schemas, permissions, lookback windows and false positives before using them
> in any production detection or response workflow.

## Hunt catalogue

| Hunt | Hypothesis | Tables | ATT&CK (indicative) |
|---|---|---|---|
| [01 Encoded PowerShell](hunts/01-encoded-powershell.kql) | Encoded or obfuscated PowerShell may hide execution intent | DeviceProcessEvents | T1059.001, T1027 |
| [02 Script-based downloads](hunts/02-powershell-downloads.kql) | Scripting hosts may download remote content | DeviceProcessEvents | T1059.001, T1105 |
| [03 Office child processes](hunts/03-office-child-processes.kql) | Office spawning interpreters can indicate document-based execution | DeviceProcessEvents | T1204.002 |
| [04 Scheduled-task persistence](hunts/04-scheduled-task-persistence.kql) | Unexpected task registration may create persistence | DeviceProcessEvents | T1053.005 |
| [05 Event log clearing](hunts/05-event-log-clearing.kql) | Attackers may clear local Windows event logs | DeviceProcessEvents | T1070.001 |
| [06 Script hosts + network](hunts/06-script-network-connections.kql) | Script interpreter connections to public IPs warrant review | DeviceNetworkEvents | T1059, T1105 |
| [07 Local administrators modification](hunts/07-local-admin-group-change.kql) | New local administrators can indicate privilege escalation | DeviceProcessEvents | T1098 |
| [08 RDP then scripting](hunts/08-rdp-then-scripting.kql) | Remote logons followed by scripted activity can suggest hands-on-keyboard access | DeviceLogonEvents, DeviceProcessEvents | T1021.001, T1059 |

## Quick start

1. Open **Microsoft Defender portal → Hunting → Advanced hunting** (navigation may vary).
2. Check your permissions and confirm the table exists in the schema pane.
3. Open a `.kql` file, copy the query into Advanced hunting and select a suitable time range.
4. Execute in **read-only** hunting mode. Review the raw events and process trees.
5. Follow [triage guidance](docs/triage-guide.md); record expected admin activity and tune only after reviewing true/false positives.

Queries use a bounded lookback and project investigation fields; defaults are illustrative.
They are not drop-in enterprise detections. **No query modifies endpoints.**

## Quality controls

- `python3 scripts/validate_queries.py` — checks file presence and documentation headers (not KQL semantics).
- [Hunting methodology](docs/hunting-methodology.md) — hypothesis, evidence, scoping and outcomes.
- [Validation checklist](docs/validation-checklist.md) — required review before operational use.

## Privacy and licence

All content is generic; no internal detection content, assets or telemetry are included.
See [SECURITY.md](SECURITY.md) and [MIT licence](LICENSE).

## References

- [Microsoft Defender XDR advanced hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)
- [DeviceProcessEvents schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)
- [DeviceNetworkEvents schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)
- [DeviceLogonEvents schema](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicelogonevents-table)
- [Microsoft query best practices](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-best-practices)
- [MITRE ATT&CK Enterprise](https://attack.mitre.org/matrices/enterprise/)
