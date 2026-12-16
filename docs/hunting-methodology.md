# Repeatable threat-hunting methodology

1. **State a falsifiable hypothesis.** Example: “Unusual Office child processes
   may indicate document-driven execution”.
2. **Check telemetry.** Validate table availability, endpoint onboarding,
   sensor health, timestamps, and scope (including excluded devices).
3. **Baseline first.** Review common processes, approved automation and
   enterprise-specific admin tools before assigning suspicion.
4. **Run a bounded query.** Start small; avoid large joins and unrestricted
   lookbacks in high-volume tenants.
5. **Pivot.** Process lineage, signing information, user logons, network
   destinations, file prevalence, related alerts, and timeline.
6. **Document the result.** Confirmed concern, benign explained, inconclusive
   (telemetry gap), or detection improvement opportunity.
7. **Recommend measured action.** Do not isolate, block or disable systems from
   a single unvalidated query hit. Escalate through approved procedures.

## Hunt record template

- Hypothesis / ATT&CK reference:
- Time window, table and tenant scope:
- Telemetry and coverage limitations:
- Result count and baseline:
- Investigation pivots and evidence references:
- Disposition / confidence:
- Proposed improvement / owner / review date:
