# Remediation memo: simulated practice lab

Scope: 11 configuration observations from synthetic data. No real systems were accessed.
Status of every item: open, not yet retested.

## P1: fix within 24 hours

**EVENT-0008** (LAB-03, high, review)
- Action: Hold the change until a reviewer approves or rejects it.
- Retest evidence: Signed reviewer decision and current settings.

**EVENT-0012** (LAB-03, high, review)
- Action: Hold the change until a reviewer approves or rejects it.
- Retest evidence: Signed reviewer decision and current settings.

**EVENT-0022** (LAB-02, high, allow)
- Action: Confirm the change was authorized; roll it back if not.
- Retest evidence: Approval record, or settings before and after rollback.

## P2: fix within 7 days

**EVENT-0003** (LAB-01, high, deny)
- Action: Confirm the change stayed blocked and find the source.
- Retest evidence: Log showing the block and unchanged settings.

**EVENT-0007** (LAB-03, medium, allow)
- Action: Confirm the change was authorized; roll it back if not.
- Retest evidence: Approval record, or settings before and after rollback.

**EVENT-0019** (LAB-01, medium, review)
- Action: Hold the change until a reviewer approves or rejects it.
- Retest evidence: Signed reviewer decision and current settings.

**EVENT-0023** (LAB-01, medium, review)
- Action: Hold the change until a reviewer approves or rejects it.
- Retest evidence: Signed reviewer decision and current settings.

## P3: fix within 30 days

**EVENT-0006** (LAB-03, low, review)
- Action: Hold the change until a reviewer approves or rejects it.
- Retest evidence: Signed reviewer decision and current settings.

**EVENT-0010** (LAB-02, low, allow)
- Action: Confirm the change was authorized; roll it back if not.
- Retest evidence: Approval record, or settings before and after rollback.

**EVENT-0015** (LAB-02, low, allow)
- Action: Confirm the change was authorized; roll it back if not.
- Retest evidence: Approval record, or settings before and after rollback.

**EVENT-0016** (LAB-01, low, deny)
- Action: Confirm the change stayed blocked and find the source.
- Retest evidence: Log showing the block and unchanged settings.
