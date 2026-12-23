# NIST CSF 2.0 Current and Target Organizational Profile

**Document ID:** YLE-CSF-PR-001 | **Version:** 0.3  
**Scenario assessment date:** December 22, 2026  
**Analyst:** Rotimi Olayinka Jr. | **Assessment type:** Educational simulation

> No real-company security assessment occurred. Every status reflects a deliberately fictional, scoped scenario benchmark or tabletop input. CSF outcomes are paraphrased from NIST CSWP 29, Appendix A. The profile selects 18 outcomes, not the complete CSF Core; it does not establish certification or compliance.

## Assessment method

1. Select applicable outcomes across the six functions in the modeled five-person business.
2. Compare the [synthetic control inputs](../03-evidence/simulated-control-evidence.md) against the chosen risk-based, scoped assessment criteria.
3. Assign status with an evidence ID and rationale; record unknowns separately.
4. Propose the target outcome and measurable acceptance criteria with preliminary business priority.
5. In Phase 4, evaluate associated risk scenarios independently; status and target priority are not risk scores.

Status definitions (project-specific, not NIST Tiers):

- **Achieved:** case input supports the selected benchmark in its defined scope.
- **Partially achieved:** case input supports some but not all of the selected benchmark.
- **Not achieved:** affirmative case input shows the benchmark is not met.
- **Not assessed:** evidence is inadequate to determine achievement; follow-up required.
- **Not applicable:** documented scope rationale would make an outcome irrelevant (none among the selected outcomes).

Target priorities are proposed to reflect modeled business importance, not real owner-approved risk ratings. All selected targets below seek achievement of the scoped benchmark. Outcomes beyond the scope of this profile remain unassessed and are not included in counts.

## Profile comparison matrix

| CSF outcome | Outcome focus (paraphrased) | Applicability / selected benchmark | Synthetic Current Profile and rationale | Evidence | Current status | Target Profile / acceptance criteria | Target priority |
|---|---|---|---|---|---|---|---|
| GV.RR-02 | Accountability and authority for cyber risk | Five modeled staff; responsibilities, alternate decision authority and escalation understood | Roles are assigned, but backup decision and escalation authority are undefined | SYN-003 | Partially achieved | Approved responsibility matrix including alternate and escalation authority; all 5 acknowledge it | High |
| GV.PO-01 | Cyber risk policy established, communicated and applied | Business-wide basic security expectations | Scenario explicitly stipulates absence of a cybersecurity policy | SYN-003 | Not achieved | Issue owner-approved policy with essential account, data and incident handling rules; 5/5 acknowledgements; scenario enforcement review | High |
| GV.RM-06 | Standard risk-rating and prioritization method | Consistent case risk reporting | Documented 3×3 rubric communicated to all 5 modeled staff | SYN-003 | Achieved | Maintain rubric, categories and priority rules; demonstrate 5/5 acknowledgement and sample risk-record review | Medium |
| ID.AM-01 | Maintained hardware inventory | All 13 modeled endpoints accounted for with review and owner | Pre-assessment list contains only 10/13 endpoints (76.9%); three known IDs absent | SYN-001, SYN-004 | Partially achieved | 13/13 modeled devices reconciled, with owner/role and recurring inventory review | High |
| ID.AM-02 | Maintained inventory of managed software, services and systems | Seven modeled system/service groups recorded and kept current | 7/7 listed with responsible roles; modeled reconciliation and change process stipulated | SYN-002, SYN-004 | Achieved | Maintain 7/7 modeled groups, record changes and retain monthly reconciliation evidence | Medium |
| ID.AM-07 | Maintained designated data inventories | Six modeled information types with owner, class and storage category | 3/6 data types (50%) documented in legacy register | SYN-002, SYN-004 | Partially achieved | 6/6 types recorded with designated metadata and periodic review | Medium |
| PR.AA-03 | Authentication for scoped identities | Appropriate authentication, including locally selected MFA benchmark for 5 high-risk business identities | All 5 use password authentication; 3/5 (60%) meet local MFA goal. Partial relative to risk-based benchmark, not claim of a NIST MFA mandate | SYN-005 | Partially achieved | 5/5 scoped identities use approved MFA; document exceptions or recovery procedures; verify against fixture or lab | High |
| PR.AT-01 | General cybersecurity awareness | All 5 modeled staff trained in relevant safe practices | 4/5 (80%) completed simulated training | SYN-005 | Partially achieved | 5/5 complete training and demonstrate understanding through short knowledge check | Medium |
| PR.DS-11 | Backups created, protected, maintained and tested | Critical modeled document store; recoverable protected backups | Daily jobs stipulated successful and access restricted; no restore test | SYN-006 | Partially achieved | Document backup protections and retention; demonstrate successful isolated restore of synthetic files with integrity checks | High |
| DE.CM-06 | Monitor external service providers | Four selected critical providers monitored for relevant notifications | 2/4 providers have assigned notification review; two lack monitoring process | SYN-007 | Partially achieved | 4/4 have relevant monitoring coverage, responsible role and documented sample alert review | High |
| DE.CM-09 | Monitor computing hardware/software/data for adverse events | All 13 modeled endpoints included in security monitoring | Case explicitly stipulates no endpoint security alert review or monitoring | SYN-007 | Not achieved | Document monitoring scope and assigned review; demonstrate representative alerts and response for modeled endpoints | High |
| DE.AE-08 | Declare incidents against defined criteria | Consistent incident declaration in modeled workflows | No defined or consistently applied incident threshold | SYN-007 | Not achieved | Define incident criteria; demonstrate consistent declaration against three synthetic cases | High |
| RS.MA-02 | Triage and validate incident reports | Three fictional reports in tabletop sample | All 3/3 triaged and validated in discussion exercise | SYN-008 | Achieved | Maintain triage checklist; repeat sample exercise with 3/3 validated reports | Medium |
| RS.MA-03 | Categorize and prioritize incidents | Three fictional reports in tabletop sample | 2/3 categorized and prioritized; one incomplete | SYN-008 | Partially achieved | Define categories/severity; show 3/3 appropriately classified in tabletop | High |
| RS.CO-02 | Notify appropriate incident stakeholders | Defined notification requirements of fictional exercise only | 0/3 scenario cases received required notifications; worksheet states no assigned notification process | SYN-008 | Not achieved | Notification matrix and tabletop demonstrate all required parties notified in all 3 cases; actual legal requirements outside scope | High |
| RC.RP-03 | Verify backup integrity before restoration | Recovery decision steps in one fictional tabletop | Proposed use of backup without integrity-check step; scoped missed decision criterion, not a technical finding | SYN-009 | Not achieved | Include pre-restore backup integrity validation in recovery checklist; exercise decision step and separately conduct isolated lab check | High |
| RC.RP-05 | Verify restored assets and return to normal operation | Critical document store recovery integrity and operating status | Discussion-only exercise; no technical restore evidence or results | SYN-009 | Not assessed | Perform documented isolated test restore, compare synthetic-file checksums, confirm sample services/workflows meet recovery acceptance criteria | High |
| RC.CO-03 | Communicate recovery progress | Three designated stakeholder roles in fictional recovery exercise | Owner informed; coordinator and provider contact not updated (1/3) | SYN-009 | Partially achieved | Recovery update template and exercise show 3/3 designated roles notified at defined checkpoints | Medium |

## Profile summary (18 selected outcomes)

| Function | Achieved | Partially achieved | Not achieved | Not assessed | Total |
|---|---:|---:|---:|---:|---:|
| Govern | 1 | 1 | 1 | 0 | 3 |
| Identify | 1 | 2 | 0 | 0 | 3 |
| Protect | 0 | 3 | 0 | 0 | 3 |
| Detect | 0 | 1 | 2 | 0 | 3 |
| Respond | 1 | 1 | 1 | 0 | 3 |
| Recover | 0 | 1 | 1 | 1 | 3 |
| **Total** | **3** | **9** | **5** | **1** | **18** |

- 14 of 18 outcomes have identified gaps relative to selected scenario targets (9 partial + 5 not achieved).
- One outcome needs additional assessment (not counted as a confirmed scenario gap).
- Three outcomes achieve their selected benchmark; maintain these practices.
- No maturity percentage, NIST Tier, compliance score, or actual company finding is implied. A selected outcome's status can differ from risk severity.

## Next step

Convert the 14 scenario gap outcomes into risk scenarios, consolidating related gaps when they contribute to the same business risk. Track RC.RP-05 as an evidence/validation action, not an established deficiency. Prioritize using the proposed 3×3 risk method and explain likelihood and impact separately. See [risk register](../05-risks/risk-register.md).

Reference: [NIST CSF 2.0, Appendix A](https://doi.org/10.6028/NIST.CSWP.29). See also the [reference list](../references.md).
