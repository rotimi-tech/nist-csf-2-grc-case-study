# Phase 3 — Synthetic control evidence dataset

**Version:** 0.3 | **Scenario date:** December 22, 2026  
**Purpose:** Supply reproducible, explicit fictional assessment inputs for a limited NIST CSF Organizational Profile.

> All records below are invented scenario fixtures, not documents obtained from YettyLuxuryEvents, real interviews, actual security settings, or technical test results. The real company was not assessed. Evidence IDs reference this file so the portfolio's conclusions can be checked against the same stated inputs.

## SYN-003 — Illustrative governance baseline

| Check | Fictional input |
|---|---|
| Assigned responsibilities | Owner accountable for security decisions; coordinators handle accounts; operations staff report device issues. No alternate security decision-maker or escalation authority is assigned. |
| Policy | Scenario explicitly states that no organization-wide cybersecurity policy has been created or communicated. |
| Risk rating procedure | Modeled owner approved a documented 3×3 likelihood × impact rubric and communicated it to all five modeled staff. It specifies risk documentation, categories and prioritization; a fictional 5-of-5 acknowledgement list is part of the fixture. |

Limit: These are scenario premises, not verified policy documents or acknowledgements.

## SYN-004 — Illustrative legacy asset registers

| Register | Modeled population | Entries in fictional pre-assessment record | Gap |
|---|---:|---|---|
| HW — endpoints | 13 | LAP-01–04, DESK-01, MOB-01–03, TAB-01–02 (10 entries) | MOB-04, MOB-05, TAB-03 absent |
| SYS — service groups | 7 | SYS-01 through SYS-07, all assigned to responsible roles; a monthly reconciliation and change log are stipulated in the scenario | None for the selected service-group scope |
| DATA — designated information types | 6 | DATA-01, DATA-02, DATA-04 with owner, class and storage category | DATA-03, DATA-05, DATA-06 absent |

The complete Phase 2 analyst inventory provides the synthetic reference population; this fixture represents the modeled organization's *pre-assessment* records. It is not evidence that the real organization maintains these records.

## SYN-005 — Illustrative authentication and training baseline

The model includes five named staff account identities in an illustrative business account environment. This is a simplified identity-level scope, not an inventory of all application accounts, service identities or hardware authentication.

| Modeled staff identity | Password authentication | MFA for scoped business identity | General security awareness training |
|---|---|---|---|
| U-01 (owner) | Required | Enabled | Completed |
| U-02 (coordinator) | Required | Enabled | Completed |
| U-03 (coordinator) | Required | Enabled | Completed |
| U-04 (operations) | Required | Not enabled | Completed |
| U-05 (operations) | Required | Not enabled | Not completed |
| **Coverage** | 5/5 | 3/5 | 4/5 |

Local assessment target for PR.AA-03: require appropriate authentication including MFA for all five scoped business identities given the modeled sensitivity. MFA is a case-specific risk treatment, not the literal wording or a universal mandate of the subcategory.

## SYN-006 — Illustrative backup baseline

The scenario stipulates daily scheduled backups of the modeled critical cloud document store (SYS-05); seven recent fictional job records are marked successful. Backup access is restricted to a separate authorized backup administrator role. No restore test has been completed, and backup protection against all relevant threats has not been validated.

Limit: Job completion does not establish restorability, integrity or full backup resilience. Other systems are outside this specific backup sample.

## SYN-007 — Illustrative detection baseline

- Four selected high-criticality outsourced services (messaging, email, cloud storage, payment processing) are in the provider-monitoring sample. Security notifications are received and reviewed for email and cloud storage; the other two have no assigned monitoring or review process.
- The scenario explicitly stipulates no active security alert review or other monitoring for the modeled 13 endpoints.
- No documented or consistently applied threshold exists for declaring an observed adverse event a cybersecurity incident; staff react case by case.

Limit: Monitoring is scoped to four modeled providers and thirteen endpoints. No actual logs, network monitoring or real incidents were analyzed.

## SYN-008 — Illustrative incident response tabletop worksheet

A fictional discussion exercise supplies three adverse-event reports. The following is stipulated as its worksheet output (not actual incident reports).

| Exercise case | Report | Triaged and validated? | Categorized and prioritized? | Stakeholder notification |
|---|---|---|---|---|
| EX-01 | Suspected account compromise | Yes; corroborating simulated alert referenced | Yes; high | None; scenario required owner and service-provider notice |
| EX-02 | Missing business device | Yes; device ID confirmed against case data | Yes; medium | None; scenario required owner notice |
| EX-03 | Unavailable booking service | Yes; simulated outage corroborated | No | None; scenario required owner and coordinator notice |

The scenario says no notifications were performed during the exercise despite the stipulated notification requirements and no preassigned notification procedure. No claim about real legally required notification is made.

## SYN-009 — Illustrative recovery tabletop worksheet

In a fictional discussion-only recovery exercise involving the modeled cloud document store:

- Participants proposed using the latest backup without performing or including an integrity check; the exercise worksheet explicitly omits pre-restore verification.
- No technical restore or operational validation was performed, and there are no restoration results to assess. The case does not stipulate that technical verification is absent across actual operations.
- A recovery progress update was simulated to the owner. The exercise's designated audience also included an event coordinator and a relevant service-provider contact, neither of whom received a simulated update.

Limit: This tests only decision steps in a fictional tabletop. It is not a backup integrity test, data restore, proof of technical recovery or an actual incident.

## Evidence quality

All seven inputs are labeled synthetic. Their internal consistency can be reviewed, but they cannot verify the real company's practices. Later lab validation, if undertaken, must generate actual reproducible artifacts in an isolated environment and remain distinct from the real company.
