# 30-60-90 day remediation roadmap — proposed

**Document ID:** YLE-CSF-AP-001 | **Version:** 1.0  
**Analyst:** Rotimi Olayinka Jr.  
**Scope:** Fictional case study. Day 0 means a hypothetical kickoff following modeled approval. No real owner approved a deadline, budget or action, and no production controls have been changed.

## Plan of action and milestones (POA&M)

Each entry links to the [risk register](../05-risks/risk-register.md) and the [CSF profile](../04-assessment/csf-profile.md). A modeled owner is accountable for all risk decisions; the responsible roles below execute or coordinate work. Priorities reflect risk severity and dependencies; enabling governance work is brought forward despite its moderate score.

| Action ID | Risk / follow-up | Priority & target | Responsible role | Proposed remediation | Acceptance criteria and evidence | Status |
|---|---|---|---|---|---|---|
| A-01 | R-01 | High; Day 30 | Owner / coordinators | Require suitable MFA for all five scoped identities, review recovery methods, complete awareness training | 5/5 MFA and 5/5 training; documented sample checks; approved recovery procedures | Proposed |
| A-02 | R-04 | Moderate; Day 30 (enabler) | Owner | Define security roles, alternate decision authority and escalation; create and communicate basic security policy | Approved responsibility matrix and policy; 5/5 acknowledgements; scenario enforcement review | Proposed |
| A-03 | R-06 | High; Day 30 | Owner / coordinators | Define incident declaration and severity criteria, reporting/escalation and notification matrix; repeat three-case tabletop | 3/3 declared consistently, categorized and prioritized; required recipients notified in all 3; retain exercise records | Proposed |
| A-04 | R-07; F-01 | High; Day 30 | Owner / designated backup role | Establish protected backup process and pre-restore verification; validate recovery of synthetic sample; document operating acceptance criteria | Document protection/retention; clean sample pre-/post-restore integrity checks and sample record usability; reject bad backups; actual modeled operation requires separate reassessment | Lab procedure demonstrated only (LAB-001); case implementation pending |
| A-05 | R-02 | High; Day 60 | Owner / operations | Reconcile 13 modeled devices, assign ownership and repeat review; implement risk-appropriate endpoint monitoring | 13/13 assets inventoried and monitored in case scope; representative alerts reviewed; recurring procedure documented | Proposed |
| A-06 | R-05 | High; Day 60 | Owner / coordinators | Establish alert subscriptions and review responsibility for all four scoped provider categories | 4/4 monitored; representative notification reviewed and routed in exercise | Proposed |
| A-07 | R-03 | Moderate; Day 60 | Owner / coordinators | Complete information inventory and classification, assign responsible roles and review handling requirements | 6/6 modeled data types with owner, class, storage metadata and scheduled review | Proposed |
| A-08 | R-08 | Moderate; Day 90 | Owner / operations | Establish recovery update template, recipient roles and checkpoints; repeat communications tabletop | 3/3 designated stakeholder roles receive simulated progress updates at agreed checkpoints | Proposed |
| A-09 | All eight risks / maintain achieved outcomes | Day 90; ongoing | Owner / student analyst (case review) | Review KPI evidence, maintain risk method and system inventory and triage practices; reassess Current Profile and residual risk | Check every linked outcome against evidence; record reviewer, date, status, unresolved gaps and risk-rating rationale | Proposed |

## Roadmap overview

| Milestone | Work | Timing rationale |
|---|---|---|
| First 30 days — protect and prepare | A-01 MFA/training; A-02 policy/authority; A-03 incident decisions; A-04 backup validation | Highest-ranked exposure, governance dependencies, response readiness and recovery viability |
| Days 31–60 — expand visibility | A-05 device inventory and monitoring; A-06 provider monitoring; A-07 data inventory | Inventory and service visibility require consistent ownership and ongoing review |
| Days 61–90 — verify and improve | A-08 recovery communications; A-09 profile/risk review | Establish repeatable coordination and review results against evidence |

Proposed resource considerations: staff time, account/provider settings, suitable monitoring access and backup capacity. Product selection, cost and real implementation effort are unknown; the modeled owner must assess feasibility before implementation.

## Closure and risk reassessment

1. Implement only authorized actions; for this case study, use fictional records or an isolated lab.
2. Define the evidence required in advance. Record scope, test method, results, limitations, and validation date.
3. A passed lab test demonstrates the procedure in the lab only; it cannot make a business-level scenario or real control achieved by itself.
4. Update Current Profile only when scope-matched evidence supports a new assessment status. Retain the previous profile baseline and any exceptions.
5. Re-rate likelihood and impact for each risk using validated evidence; record residual-risk rationale and unresolved issues. Accept any remaining risk only through an accountable owner decision.
6. Track ongoing performance using the [KPI and KRI plan](kpi-dashboard.md). Do not equate a percentage improvement in one control metric with a percentage reduction in enterprise risk.

**Current disposition:** All eight modeled risks remain open. LAB-001 is an actual isolated demonstration of a backup verification and sample restore workflow; it is not closure of R-07, A-04, F-01, or any real business weakness. No residual risk scores or organizational improvements have been verified.
