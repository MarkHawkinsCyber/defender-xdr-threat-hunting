# Triage guidance for the query catalogue

| Hunt | Initial triage pivots | Common benign explanation |
|---|---|---|
| Encoded PowerShell | Decode only in a controlled analysis environment; correlate parent, user, network and file activity | Enterprise deployment/management scripts |
| Remote download | URL/domain reputation, process ancestry, asset role, output file | Deployment and update automation |
| Office child interpreter | Parent Office document, prevalence, child command line and chain | Approved macros/add-ins |
| Scheduled task | Task name, author, execution target, machine role | Software installation/scheduled maintenance |
| Log clearing | Security approval/ticket, account, simultaneous endpoint detections | Controlled incident response or maintenance |
| Script network | Destination, TLS context, user, prevalence, external owner | Cloud management and API automation |
| Admin group changes | Account added, approval, host criticality, lateral movement signs | Approved local-admin provisioning |
| RDP + scripting | Source IP, approved session, device owner, resulting execution | Systems administration |

Record evidence references, not confidential raw logs, in a **private** incident
management system. Thresholds and ATT&CK mappings are hypotheses, not verdicts.
