# Cybersecurity risk register — simulated case study

**Document ID:** YLE-CSF-RR-001 | **Version:** 0.4  
**Scenario assessment date:** December 22, 2026  
**Analyst:** Rotimi Olayinka Jr.

> This register evaluates a fictional small event-design and planning business inspired by public business context. The risks, likelihood/impact ratings, control states and owners are synthetic, not findings or ratings about YettyLuxuryEvents. No real incidents, financial losses, vulnerability scans or technical tests are claimed.

## 1. Assessment methodology

This register supports the gap analysis/action-planning step in NIST SP 1301 and is informed by the CSF 2.0 risk-assessment outcomes ID.RA-03 through ID.RA-06. It does not assess additional CSF outcomes or extend the count of 18 in the existing [Organizational Profile](../04-assessment/csf-profile.md).

For each risk, identify the threat/event, condition that enables the event, affected asset/process, plausible business consequence and existing modeled safeguards. Related control gaps are consolidated when they contribute to the same risk scenario. Ratings represent **estimated current risk with modeled existing safeguards**, not inherent risk (before safeguards) or verified residual risk (after treatment).

### Local qualitative scoring model

Compare scenarios over an illustrative 12-month planning horizon. Likelihood is relative, not a statistical probability or forecast. No actual incident frequencies or loss amounts are available.

| Score | Likelihood (L) | Impact (I) |
|---:|---|---|
| 1 | Relatively unlikely given the modeled condition and safeguards | Limited, readily recoverable disruption or localized harm |
| 2 | Plausible given the modeled exposure and safeguards | Material interruption, privacy concern, rework or financial/operational impact |
| 3 | Comparatively likely given the modeled exposure and limited safeguards | Major disruption of critical activities, serious privacy harm or materially impaired business continuity |

**Current risk score = L × I.** Bands: Low = 1–2; Moderate = 3–4; High = 6–9. A product of 5 cannot occur on this scale. This is a project-specific rubric, not mandated by NIST. The analyst selects ratings using the case premises and rationale; uncertainty remains because no operating history or real loss data is available.

Treatment options: mitigate (reduce likelihood/impact), accept (document an accountable owner's informed decision), transfer/share (allocation of exposure through a suitable arrangement), or avoid (remove the risk-bearing activity). No real owner approved any risk rating or treatment.

## 2. Risk register

The modeled asset IDs come from the [Phase 2 inventory](../02-inventory/asset-inventory.md); scenario evidence comes from the [Phase 3 fixtures](../03-evidence/simulated-control-evidence.md). All treatments and owner assignments below are proposed scenario actions. Status is open; implementation and residual-risk validation have not occurred.

| Risk ID | Risk scenario (event → consequence) | Affected assets/processes | Contributing gap outcomes | Evidence | L | I | Score | Rating | Proposed owner role | Treatment / proposed control |
|---|---|---|---|---|---:|---:|---:|---|---|---|
| R-01 | Compromised staff account could expose customer information or disrupt bookings and communications | SYS-02, SYS-03, SYS-05; DATA-02, DATA-04 | PR.AA-03, PR.AT-01 | SYN-005 | 3 | 3 | 9 | High | Owner | Mitigate: complete scoped MFA coverage, awareness training and safe recovery procedures |
| R-02 | A lost, unmanaged or compromised endpoint may escape identification and monitoring, delaying response and disrupting operations | HW-01–HW-04; 13 endpoints | ID.AM-01, DE.CM-09 | SYN-001, SYN-004, SYN-007 | 3 | 2 | 6 | High | Owner | Mitigate: reconcile inventory and establish endpoint monitoring and review |
| R-03 | Incomplete data inventory could cause inconsistent handling of sensitive records or overlooked protection requirements | DATA-03, DATA-05, DATA-06; information handling | ID.AM-07 | SYN-002, SYN-004 | 2 | 2 | 4 | Moderate | Owner | Mitigate: complete data register, assign responsible roles and review classifications |
| R-04 | Unclear escalation authority and absent cyber policy could produce inconsistent security decisions during staff absences or operational changes | Organization-wide governance | GV.RR-02, GV.PO-01 | SYN-003 | 2 | 2 | 4 | Moderate | Owner | Mitigate: define roles/alternate escalation and establish an approved security policy |
| R-05 | External provider disruption or security event may go unnoticed, extending interruption of customer inquiries or payment workflows | SYS-02, SYS-03, SYS-05, SYS-06 | DE.CM-06 | SYN-007 | 2 | 3 | 6 | High | Owner | Mitigate: assign provider alert monitoring and review for 4/4 scoped services |
| R-06 | Inconsistent incident declaration, priority or stakeholder notification could delay coordinated action and increase business disruption or exposure | Incident management; all critical modeled services | DE.AE-08, RS.MA-03, RS.CO-02 | SYN-007, SYN-008 | 2 | 3 | 6 | High | Owner | Mitigate: implement incident criteria, severity rubric and notification matrix; exercise against case scenarios |
| R-07 | A failed or untrustworthy restore after disruption could lead to prolonged loss of contracts, quotations and other critical records | SYS-05; DATA-02, DATA-03, DATA-04 | PR.DS-11, RC.RP-03 | SYN-006, SYN-009 | 2 | 3 | 6 | High | Owner | Mitigate: establish backup protection and integrity checks; validate recovery with isolated test restore |
| R-08 | Incomplete recovery updates could cause misaligned staff or provider actions, delaying the restoration of event operations | Recovery communication; SYS-05 and event coordination | RC.CO-03 | SYN-009 | 2 | 2 | 4 | Moderate | Owner | Mitigate: establish recovery notification roles, checkpoints and tabletop validation |

## 3. Rating rationale and existing safeguards

| Risk ID | Modeled conditions and existing safeguards | Likelihood rationale | Impact rationale / uncertainty |
|---|---|---|---|
| R-01 | 5/5 scoped identities require passwords; 3/5 meet the local MFA benchmark; 4/5 staff completed awareness training. | L3: relative exposure is elevated because two scoped identities lack the selected stronger authentication measure and one staff member lacks training; no actual attack frequency is known. | I3: access to critical booking communications and confidential documents could materially impair operations or disclose data; actual permissions and loss amounts are unknown. |
| R-02 | 10/13 devices are in the legacy register; no endpoint alert review is stipulated. | L3: known coverage gaps and absent monitoring create comparatively elevated opportunity for an endpoint event to escape notice; no actual incident is known. | I2: localized device event could require rework, replacement and operational interruption; more severe consequences may occur depending on affected data and controls not modeled. |
| R-03 | Legacy register records 3/6 designated data types; the scenario includes a proposed complete analyst inventory. | L2: incomplete business-maintained metadata makes handling errors plausible, not inevitable. | I2: gaps could cause handling or access mistakes and material rework. Actual volume, retention and legal obligations were not assessed. |
| R-04 | Owner and staff roles exist; no alternate authority or escalation assignment; no business-wide cyber policy. | L2: ambiguity can arise during absences and operational changes; some roles are already assigned. | I2: inconsistent decisions may interrupt work or delay response. No actual policy incident, legal violation or loss is established. |
| R-05 | 2/4 selected providers have modeled security-notification review; two lack a review process. | L2: missed notifications are plausible because half the scoped providers lack assigned review; supplier incident rates are unknown. | I3: delays during disruption of customer messaging or payment processing may materially impair critical event or cash-flow operations. No loss estimate available. |
| R-06 | 3/3 modeled tabletop reports were triaged; 2/3 categorized/prioritized; 0/3 received required tabletop notifications; incident criteria absent. | L2: the fictional discussion exercise demonstrates process gaps, while working triage provides a partial safeguard; this is not an empirical incident probability. | I3: delayed coordinated response could increase duration and severity of operational disruption or disclosure, conditional on incident scope. |
| R-07 | Daily modeled cloud backup jobs successful and access restricted; no restore test; fictional exercise omitted pre-restore integrity check. | L2: recovery failure is plausible because restorability and integrity remain uncertain; backup creation provides partial protection. No actual recovery failure is alleged. | I3: prolonged inability to access critical documents could undermine contractual obligations and delivery of events. No actual downtime, restoration duration or contractual breach measured. |
| R-08 | Fictional recovery exercise delivered update to owner; two other designated roles were not updated. | L2: informal coordination with partial coverage makes missed updates plausible. | I2: scheduling and recovery decisions may be delayed; actual dependency or delay metrics unknown. |

## 4. Risk heat map

Rows = impact; columns = likelihood. Each ID appears once. Color labels correspond to the rubric and are independent of CSF assessment status.

| Impact ↓ / Likelihood → | 1 — Relatively unlikely | 2 — Plausible | 3 — Comparatively likely |
|---|---|---|---|
| **3 — Major** | Moderate (3); — | High (6); R-05, R-06, R-07 | High (9); R-01 |
| **2 — Material** | Low (2); — | Moderate (4); R-03, R-04, R-08 | High (6); R-02 |
| **1 — Limited** | Low (1); — | Low (2); — | Moderate (3); — |

| Severity | Count |
|---|---:|
| High | 5 |
| Moderate | 3 |
| Low | 0 |
| **Total** | **8** |

No low-rated risks in this selected dataset does not mean the organization or broader fictional environment lacks low risks; selection emphasizes the 14 known scenario gaps.

## 5. Preliminary treatment priority

1. R-01 is the highest-scored modeled risk (9): address the scoped authentication/training gap.
2. The four score-6 risks are tied numerically. Prioritize R-07 (recovery ability), R-06 (incident procedures), R-02 (endpoint visibility), and R-05 (provider monitoring) using business-criticality/dependency reasoning and available resources. This ordering is provisional and does not imply more precise numerical differences.
3. Progress the moderate risks R-03, R-04 and R-08 alongside high-risk actions where dependencies or low effort justify it. For example, governance responsibilities and policy enable coordinated incident response.
4. All proposed treatments require case-specific validation; risk ownership, due dates and acceptance criteria will be formalized in the Phase 5 action plan. Do not claim treatment completion or a reduced residual-risk score before reassessment.

## 6. Evidence follow-up (not a confirmed gap)

| Follow-up ID | Outcome | Evidence limitation | Next step | Risk-register treatment |
|---|---|---|---|---|
| F-01 | RC.RP-05 | SYN-009: a discussion-only exercise did not produce a technical restore or service-validation result | Conduct an isolated restore of synthetic files and document integrity and acceptance checks; reassess result | Related to R-07, but remains an unassessed outcome and is not counted as a separate confirmed risk gap |

## 7. Boundaries and next phase

All ratings are analyst judgments for a fictional environment. Scores are not real risk measurements, regulatory conclusions, approval decisions or predictions. No target residual scores are preassigned. Phase 5 will create measurable remediation acceptance criteria and distinguish actual isolated lab evidence from synthetic exercises. See the [action plan](../06-remediation/action-plan.md) and [NIST references](../references.md).
