# Key performance and risk indicator plan

**Version:** 1.0 | **Scope:** Fictional baseline and proposed targets; actual lab results are separated below.

KPIs assess performance of specific processes; KRIs flag potential risk exposure or deteriorating conditions. The percentages describe only the indicated modeled denominator. They do not measure overall cybersecurity maturity, compliance, or risk reduction.

| Indicator | Type | Calculation | Fictional baseline | Proposed target | Action | Review cadence |
|---|---|---|---|---|---|---|
| MFA coverage | KPI | Identities meeting local MFA benchmark / 5 | 3/5 (60%) | 5/5 (100%) | A-01 | Monthly |
| Identities not meeting MFA benchmark | KRI | Scoped identities missing MFA | 2 | 0 | A-01 | Monthly |
| General awareness completion | KPI | Completed / 5 staff | 4/5 (80%) | 5/5 (100%) | A-01 | Quarterly and onboarding |
| Device inventory coverage | KPI | Documented / 13 modeled endpoints | 10/13 (76.9%) | 13/13 (100%) | A-05 | Monthly |
| Endpoint monitoring coverage | KPI | Endpoints in monitoring scope / 13 | 0/13 (0%) | 13/13 (100%) | A-05 | Monthly |
| Unrecorded device count | KRI | 13 minus inventoried devices | 3 | 0 | A-05 | Monthly |
| Data inventory coverage | KPI | Designated types with required metadata / 6 | 3/6 (50%) | 6/6 (100%) | A-07 | Quarterly and change |
| Provider monitoring coverage | KPI | Scoped monitored providers / 4 | 2/4 (50%) | 4/4 (100%) | A-06 | Monthly |
| Case categorization and prioritization | KPI | Correctly categorized/prioritized cases / 3 | 2/3 (66.7%) | 3/3 (100%) | A-03 | Each tabletop |
| Required incident notification completion | KPI | Cases with all exercise-required notifications / 3 | 0/3 (0%) | 3/3 (100%) | A-03 | Each tabletop |
| Recovery communication coverage | KPI | Designated roles receiving update / 3 | 1/3 (33.3%) | 3/3 (100%) | A-08 | Each tabletop |
| Documented restore testing | KPI | Restore tests on modeled critical store completed during review period | 0 stipulated | At least 1 validated test per quarter (proposed) | A-04 | Quarterly |
| Overdue high-risk actions | KRI | High-rated actions past assigned due milestones and unclosed | Not available; no kickoff | 0 | A-09 | Monthly |

The rubric and dates are proposed, not approved real-world commitments. Baselines come from SYN-003 through SYN-009 in the [evidence register](../03-evidence/evidence-register.md). Reconfirm denominators and definitions when scope changes.

## Separate actual isolated-lab measurement

LAB-001 executed five scripted tests using three synthetic files:

- 5/5 tests passed, including three expected rejection tests.
- 3/3 synthetic files restored and matched the trusted source manifest; their sample JSON records were readable and correct.
- No actual modeled service or company system was restored. This result is not a 100% real-world backup success rate and does not change the modeled business KPI baseline.

See the [validation report](../08-validation/validation-report.md) and [raw machine-generated results](../08-validation/lab-results.json).
