# SWYNEX Task 4: Remediation report
Simulated authorized practice lab using fictional (synthetic) data.

## Files
- Input: `practice-data.csv`
- Script: `write_memo.py`
- Output: `remediation-memo.md`
- Validation: `validation-results.csv`, `test-log.txt`

## Run
`python3 write_memo.py > test-log.txt`

## Workflow
Select the 11 configuration changes, prioritise them as in Task 3, add an action and retest evidence, run 3 tests.

## Assumptions
- P1: high and not denied (24 hours). P2: high and denied, or medium (7 days). P3: low (30 days).

## Limitations
- Retest evidence is defined, not collected; no fixes were applied.
- The data has no actual configuration settings.
- `configuration_cha...` (cut off in the source preview) is taken as `configuration_change`.
- The input CSV was transcribed from a screenshot.
- T02 and T03 use synthetic test rows.
