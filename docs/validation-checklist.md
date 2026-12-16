# Before production use

- [ ] Confirm every required table and column exists in **your** Defender data.
- [ ] Review time-range, tenant licensing, data retention and ingestion delays.
- [ ] Run query against known **benign** cases, including administrative activity.
- [ ] If safe and approved, reproduce a synthetic positive using sanctioned lab activity.
- [ ] Validate false positives and misses with your security team; document exclusions.
- [ ] Validate KQL syntax and performance in the Microsoft portal.
- [ ] Determine whether an investigation-only hunt or a detection rule is appropriate.
- [ ] Define severity, owner, escalation, audit trail and review cadence.
- [ ] Never promote directly from portfolio code to automated response.

Static linting in this repository checks documentation convention **only**.
