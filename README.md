# NIST CSF 2.0 | Small-Business GRC Case Study

**Analyst:** Rotimi Olayinka Jr.  
**Case inspiration:** YettyLuxuryEvents (public business context)  
**Framework:** NIST Cybersecurity Framework (CSF) 2.0  
**Version:** 1.1 | **Project status:** Portfolio deliverables prepared; organizational remediation is proposed, not implemented.

> **Educational simulation.** This project is not an assessment or audit of YettyLuxuryEvents. Public business context is distinguished from fictional staffing, systems, data flows, security control states, and risk scenarios. An actual isolated Python lab uses synthetic files only. No real business security weakness, technical test, remediation, compliance status, or risk reduction is claimed.

## Learn and reproduce the project

New to GRC? Start with the [junior analyst field guide](09-portfolio/analyst-field-guide.md) for the reasoning behind each deliverable. Use the [practice workbook and answer key](09-portfolio/analyst-practice-workbook.md) to reproduce calculations, practice evidence-to-risk traceability, rerun the lab, and prepare for interview questions. The guides teach the workflow; personal mastery requires completing the exercises.

## Project overview

This portfolio demonstrates governance, risk management and compliance (GRC) practices for a modeled five-person event-design and planning business. Its scope includes 13 fictional endpoints, seven system/service groupings and six designated data types. The work follows the organizational profile process in NIST SP 1301.

| 18 selected outcomes | 14 simulated gaps | 8 modeled risks | 5 isolated lab tests |
|---:|---:|---:|---:|
| Six NIST CSF functions | Nine partial; five not achieved | Five high; three moderate | Five passed |

The selected outcomes are not an exhaustive framework assessment. One outcome remains unassessed in the case.

## Assessment and prioritization

| Function | Achieved | Partial | Not achieved | Not assessed |
|---|---:|---:|---:|---:|
| Govern | 1 | 1 | 1 | 0 |
| Identify | 1 | 2 | 0 | 0 |
| Protect | 0 | 3 | 0 | 0 |
| Detect | 0 | 1 | 2 | 0 |
| Respond | 1 | 1 | 1 | 0 |
| Recover | 0 | 1 | 1 | 1 |
| **Total** | **3** | **9** | **5** | **1** |

A local likelihood × impact rubric consolidates 14 scenario gaps into eight risk scenarios. The highest-ranked case risk is account compromise (9/9); four additional high risks score 6/9. The proposed treatments are not real-world implementation results.

## 30-60-90-day roadmap

| 0–30 days | 31–60 days | 61–90 days |
|---|---|---|
| Authentication and training | Inventory and endpoint visibility | Recovery communication |
| Governance and incident decision procedures | Provider monitoring and data classification | KPI review and reassessment |
| Backup integrity validation | Review evidence for coverage | Residual risk reassessment |

All eight modeled risks remain open. Days refer to hypothetical kickoff, not actual deadlines.

## Deliverables

| Phase | Artifact | What it demonstrates |
|---|---|---|
| 1 | [Assessment charter](01-scope/assessment-charter.md) | Scope, methodology and stakeholder roles |
| 1 | [Discovery record](01-scope/discovery-questions.md) | Context, permission reported by user and limitations |
| 2 | [Asset and data inventory](02-inventory/asset-inventory.md) | Identification, classification and prioritization |
| 2 | [Illustrative data flow](02-inventory/data-flow.md) | Workflow and dependencies |
| 2–3 | [Evidence register](03-evidence/evidence-register.md) | Traceability and provenance labels |
| 3 | [Synthetic control evidence](03-evidence/simulated-control-evidence.md) | Seven fictional control and tabletop fixtures |
| 3 | [Current and Target Organizational Profile](04-assessment/csf-profile.md) | Evidence-linked assessment of 18 outcomes |
| 4 | [Risk register and heat map](05-risks/risk-register.md) | Eight scored risk scenarios and proposed treatment |
| 4 | [Gap-to-risk crosswalk](05-risks/gap-to-risk-crosswalk.md) | Full traceability of 14 selected gaps |
| 5 | [Remediation plan](06-remediation/action-plan.md) | 30-60-90-day roadmap and acceptance criteria |
| 5 | [KPI/KRI plan](06-remediation/kpi-dashboard.md) | Fictional baselines and proposed measurable targets |
| 5 | [Actual lab validation report](08-validation/validation-report.md) | Test method, observations, limitations |
| 5 | [Executive summary](07-report/executive-summary.md) | Management-level communication |
| Portfolio | [Publication checklist](publication-checklist.md) and [interview guide](09-portfolio/publishing-and-interview-guide.md) | Responsible publication and interview preparation |
| Learning | [Analyst field guide](09-portfolio/analyst-field-guide.md) and [practice workbook](09-portfolio/analyst-practice-workbook.md) | Concept-by-concept walkthrough, worked examples, lab instructions, exercises and answer key |
| Sources | [References](references.md) | Official framework and public context |

## Reproduce the lab

Run from the repository root using Python 3. No packages are required.

```bash
python3 08-validation/backup_restore_lab.py
```

The included [initial machine-generated report](08-validation/lab-results.json) records five passed tests: clean backup verification, rejection of an altered file, rejection of a missing file, rejection of an unexpected file, and successful restoration/verification of three synthetic JSON records.

The local script never connects to company systems. Passing the lab does not prove real or modeled-business-wide implementation, so no case status or residual risk rating was upgraded on the basis of this lab alone.

## Evidence and limitations

- **PUBLIC:** reviewed public context only, not control evidence.
- **REPORTED:** user-supplied information or permission, not independently corroborated.
- **SYNTHETIC:** fictional assumptions, including control states and tabletop fixtures.
- **LAB-VALIDATED:** actual reproducible isolated test, limited to its technical scope.
- **UNKNOWN:** insufficient evidence; no automatic inference of failure.

The project is a learning artifact, not a certification, audit opinion, regulatory compliance report, or real company assessment. Review and personally rerun the lab before making portfolio interview claims. Obtain approval of the final sanitized public version or anonymize the company association.
