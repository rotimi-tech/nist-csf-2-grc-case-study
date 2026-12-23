# Junior GRC analyst field guide

**Companion to the NIST CSF 2.0 small-business case study**  
**Version:** 1.1  
**Purpose:** Learn to reproduce, explain, critique, and defend the work in this repository. This is an instructional guide, not recorded evidence of the analyst's personal mastery.

## Start here: what this project actually is

A GRC analyst helps an organization understand, prioritize, manage, and communicate risk. In this case study we apply the NIST Cybersecurity Framework 2.0 (CSF 2.0) to a fictional event-planning organization inspired by public information about a real business. The selected operating model has five people, thirteen endpoints, seven service groupings and six data types. Those internal details are deliberately synthetic. The actual local Python lab was executed using artificial files only. No actual security posture, incidents, customer records, compliance or remediation of the real company was assessed.

The portfolio demonstrates the complete analytical workflow from scoping through a proposed remediation plan and an isolated validation exercise. It does not prove that a learner understands every concept simply because they possess the files. Use this guide and the accompanying [practice workbook](analyst-practice-workbook.md) to build that understanding.

## 1. The mental model: governance, risk, and compliance

| Term | Plain-English meaning | Case example |
|---|---|---|
| Governance | Who makes decisions, owns the work, and establishes expectations? | Modeled owner oversees cyber risk and approves changes. |
| Risk management | What might go wrong, how serious could it be, and what should we do? | Account compromise could interrupt bookings or expose information. |
| Compliance | How do we identify and satisfy applicable obligations, and demonstrate this with evidence? | The case assesses a selected voluntary framework, not a determination of legal or regulatory compliance. |
| Cybersecurity control | A safeguard or practice that reduces risk or supports a security outcome. | Requiring multifactor authentication for scoped identities. |
| Evidence | Information supporting an observation or determination, including its source and limitations. | The explicitly fictional identity table in SYN-005. |
| Assessment | Evaluate evidence against a defined outcome and benchmark. | Three of five identities meet the local MFA target. |
| Gap | A difference between a supported current state and the defined target. | Two identities do not meet the case's MFA benchmark. |
| Risk | A possible adverse event and consequence, given the conditions and safeguards. | Compromised accounts may expose records or disrupt customer communications. |
| Treatment | The response chosen to modify or accept a risk. | Propose stronger authentication and training. |
| Validation | Check objective acceptance criteria using scope-matched evidence. | Recheck authentication configuration; in our lab check restored file integrity. |

Do not confuse a control with a risk. "MFA is disabled" describes a condition. "Account compromise leading to disclosure or disrupted bookings" describes a risk scenario. "Enable approved MFA for five scoped identities" is a proposed treatment.

### Confidentiality, integrity and availability (CIA)

- **Confidentiality:** prevent unauthorized disclosure. Customer contact records should be accessible only to appropriate roles.
- **Integrity:** prevent unauthorized or accidental modification and ensure correctness. Invoice amounts and event schedules should remain accurate.
- **Availability:** keep information and services accessible when needed. A booking system outage close to an event could materially disrupt delivery.

A single risk may affect more than one part of CIA. The highest-ranked account-compromise scenario can affect all three.

## 2. NIST CSF 2.0 from first principles

NIST CSF 2.0 describes cybersecurity outcomes and provides a common vocabulary for managing cyber risk. It is an outcome-oriented framework: it does not prescribe a single product or universal implementation. The six Functions organize outcomes. Categories group related outcomes; Subcategories are more specific outcomes. Example: PR = Protect, AA = Identity Management, Authentication and Access Control, 03 = the numbered authentication outcome. PR.AA-03 is not a score or a requirement to use a specific vendor.

| Function | Analyst's practical question | Example in this case |
|---|---|---|
| Govern (GV) | Who sets security priorities, accountability and policy? | Clarify escalation authority and cybersecurity policy. |
| Identify (ID) | What do we have, what is important, and what risks exist? | Reconcile the thirteen modeled endpoints. |
| Protect (PR) | Which safeguards reduce exposure? | MFA, awareness training, backups. |
| Detect (DE) | How do we find potentially adverse events? | Review provider security notices and endpoint alerts. |
| Respond (RS) | What do we do after an incident is detected? | Triage, categorize, prioritize and notify. |
| Recover (RC) | How do we restore service and confirm recovery? | Verify backup integrity and communicate restoration progress. |

The Functions are related and ongoing, not six strictly sequential steps. Governance informs the others. Recovering an incident can reveal changes needed in Govern, Identify or Protect.

### Framework concepts that recruiters may ask about

- **CSF Core:** Functions, Categories and Subcategories describing cybersecurity outcomes.
- **Current Profile:** the selected outcomes and supported practices at the time of assessment, including limitations.
- **Target Profile:** the desired outcomes, priorities and goals for the defined scope.
- **Gap analysis:** compare Current and Target Profiles to identify differences and plan improvements.
- **CSF Tiers:** Partial, Risk Informed, Repeatable and Adaptive characterize the rigor of cyber-risk governance and management. The project's labels (Achieved, Partial, Not achieved, Not assessed) and its risk heat map are **not** CSF Tiers.
- **Risk-based implementation:** select practices proportionate to the modeled business objectives, risks and resources. We assess a deliberately limited set of 18 outcomes; we do not claim complete framework coverage.

Read [NIST CSWP 29](https://doi.org/10.6028/NIST.CSWP.29) for the Core and [NIST SP 1301](https://doi.org/10.6028/NIST.SP.1301) for the Organizational Profile process. The project-specific 3×3 risk rubric and 30-60-90-day plan are chosen teaching decisions, not mandated NIST scales or deadlines.

## 3. Phase 1 — Scope and assessment charter

**Files:** [charter](../01-scope/assessment-charter.md), [discovery record](../01-scope/discovery-questions.md).

### What you are handling

The assessment charter is the engagement's agreement on purpose, scope, boundaries, roles, methods and limitations. Think of it as deciding the rules before starting. It prevents scope creep, accidental access and unsupported conclusions.

### How to work through the file

1. Identify the business mission: events require timely customer communication, scheduling, records, and reliable delivery.
2. Separate the known public business descriptions from reported inputs and fictional internal assumptions.
3. Define the in-scope fictional systems, information and selected CSF outcomes.
4. Define what is out of scope: live testing, real credentials, production data, legal-compliance determination, complete assessment of providers.
5. Establish responsible roles, authorization boundaries, target priorities, and how evidence is handled.
6. Describe the output and success criteria before collecting evidence.

### Why this matters

An analyst cannot make claims beyond the scope assessed. A website portfolio may establish what the public business promotes; it does not establish MFA status, network architecture, staff count, or any internal failure. The analyst records permission as reported, not as an independently verified signed document. An actual assessment would require agreed authorization and sufficiently detailed scope before internal access.

**Learning objective:** Be able to explain how scoping protects both the organization and the credibility of the assessment.

## 4. Phase 2 — Inventory, data flow and criticality

**Files:** [asset inventory](../02-inventory/asset-inventory.md), [data flow](../02-inventory/data-flow.md), [evidence register](../03-evidence/evidence-register.md).

### Inventory: what needs protection?

- Four modeled laptops + one desktop + five phones + three tablets = thirteen endpoints.
- Seven modeled systems/services include messaging, email, booking, cloud storage, payment processing, website, and business network access.
- Six data types are classified Public, Internal, Confidential or Restricted.

Identifiers enable traceability. MOB-04 points to one modeled phone; SYS-05 is modeled cloud storage; DATA-04 represents quotes, invoices, contracts and payment-status records. An asset register includes ownership, purpose, dependencies, business criticality and supporting evidence; it is more than a list of device types.

### Data flow: how does work happen?

Customer inquiry → consultation/booking → agreements and payment status → event operations → event delivery. As data flows between steps and systems, ask who should access it, where it is stored, what dependencies are required, and what happens if a step is disrupted.

### Criticality versus risk

A system is critical if loss, alteration or unavailability would harm key business objectives. Criticality is a factor in potential impact, not a complete risk rating. A highly critical service with effective safeguards can have lower current risk than a moderately critical asset with serious exposure.

### Why the 13-device inventory does not establish achievement

The Phase 2 inventory is an analyst-created **reference population** for the case. The fictional pre-assessment register in SYN-004 lists 10 of 13. The fact that this portfolio contains 13 device IDs does not mean the modeled business maintained a complete inventory before the assessment. That distinction makes the ID.AM-01 finding coherent.

**Learning objective:** Explain why you inventory assets before evaluating controls and why the owner, dependencies and classification affect risk prioritization.

## 5. Evidence handling — demonstrate an analyst's integrity

**Files:** [evidence register](../03-evidence/evidence-register.md), [synthetic control evidence](../03-evidence/simulated-control-evidence.md).

| Evidence label | What it supports | What it does not support |
|---|---|---|
| PUB | Public facts actually reviewed, e.g., website description | Internal system or control status |
| REP | Information reported by the user | Independent verification of the report |
| SYN | Explicit fictional scenario premises | Real-company observations |
| LAB | Actual reproducible isolated test evidence | Real-business or full modeled-business control effectiveness |
| Not assessed | A documented evidence limitation | A conclusion that a control has failed |

The evidence register indexes the source, ID, collection date/description, claim and limitation. Synthetic records are transparent inputs rather than false interview transcripts, screenshots or scan findings. Lab results are generated by running included code, with the exact output retained.

### How a real analyst would evaluate a claim

Example: an owner says MFA is enabled. Record it as a reported practice. With authorization, review the scoped account list and settings, verify that each identity meets the applicable requirement, record the timestamp and limitations, and use that evidence to assign status. A single screenshot of one account would not establish full coverage of five identities. A lack of evidence also does not establish that MFA is disabled.

The essential questions are **relevance, reliability, coverage, recency, and sufficiency**. Never put real customer details or credentials in a public evidence repository.

**Learning objective:** Given a claim and one source, explain what you can state confidently and what remains unknown.

## 6. Phase 3 — Conduct the control-outcome assessment

**File:** [Current and Target Profile](../04-assessment/csf-profile.md).

The profile is the core of the assessment. Every row has a verified NIST subcategory ID, a scoped benchmark, fictional current practice, evidence ID, assessment status, measurable target and priority. The benchmark translates an abstract outcome into something the analyst can evaluate. The benchmark is project-specific; the NIST outcome itself is not a vendor-specific checklist.

### Worked example A: ID.AM-01

| Element | Analyst reasoning |
|---|---|
| Framework outcome | Maintain hardware inventory. |
| Population | 13 modeled endpoints (SYN-001). |
| Current evidence | SYN-004 lists 10 devices in the fictional legacy register. |
| Calculation | 10 ÷ 13 × 100 = 76.9% (rounded). |
| Assessment | Partially achieved: a register exists but coverage is incomplete. |
| Gap | MOB-04, MOB-05 and TAB-03 absent. |
| Target | Reconcile 13/13, assign ownership and demonstrate recurring review. |
| Traceability | ID.AM-01 → R-02 → A-05 → inventory coverage KPI. |

This is not "not achieved" because the fictional inventory covers some assets; it is not "achieved" because it omits three.

### Worked example B: PR.AA-03

| Element | Analyst reasoning |
|---|---|
| Framework outcome | Authenticate users, services and hardware. |
| Scoped local benchmark | Suitable authentication including MFA for the five selected high-risk business identities. |
| Current evidence | SYN-005: passwords required for all five; MFA enabled for three. |
| Calculation | 3 ÷ 5 × 100 = 60%. |
| Assessment | Partially achieved relative to the chosen local MFA benchmark, not a claim that NIST explicitly mandates MFA. |
| Gap | Two identities need to meet the local MFA goal. |
| Target | 5/5 identities meet approved MFA and recovery requirements. |
| Traceability | PR.AA-03 → R-01 → A-01 → MFA coverage KPI. |

### Worked example C: RC.RP-05

The fictional recovery worksheet (SYN-009) provides discussion-only evidence, not a technical restore or service operating-status test. The status is **Not assessed**, not a confirmed failure. The actual LAB-001 exercise later verifies file recovery in a separate local lab; it does not establish recovery of SYS-05 or business operating status. Keep the case outcome unassessed until scope-matched evidence exists.

### Reconcile the results

Of 18 selected outcomes: 3 achieved, 9 partially achieved, 5 not achieved and 1 not assessed. Count 14 identified scenario gaps (9 + 5); the unassessed outcome is an evidence follow-up. This is not a percentage maturity score, an enterprise compliance conclusion, or an assessment of all NIST outcomes.

**Learning objective:** Explain why each status is assigned from the evidence, and why unknown is different from failure.

## 7. Phase 4 — Turn control gaps into business risks

**Files:** [risk register](../05-risks/risk-register.md), [gap-to-risk crosswalk](../05-risks/gap-to-risk-crosswalk.md).

The risk register turns control observations into decision-relevant scenarios. The correct structure is event/threat + enabling condition + affected asset + possible business consequence + existing safeguards. Then estimate likelihood and impact, record uncertainty, propose treatment, assign an accountable role and track status.

### Risk register fields

| Field | Why it belongs in the register |
|---|---|
| Risk ID | Stable reference for actions, KPIs and follow-up |
| Scenario | What adverse event could occur, and why it matters |
| Assets and outcome IDs | What is affected and which control gaps contribute |
| Evidence | What supports the modeled condition |
| Likelihood | Relative chance of adverse outcome over the chosen planning horizon |
| Impact | Severity of possible business consequences |
| Score and rating | Consistent relative prioritization using the local scale |
| Existing safeguards | What reduces exposure today and informs current risk |
| Owner role | Who owns the modeled decision and accountability |
| Treatment and status | What is proposed and what has actually been done |

### Worked risk example: R-01

- **Threat/event:** unauthorized access following credential compromise.
- **Enabling conditions:** two of five scoped identities do not meet the local MFA goal; one of five staff training completions is missing.
- **Existing safeguards:** all five require passwords; three meet the local MFA benchmark; four have completed modeled awareness training.
- **Affected assets:** simulated communications and file services, customer/contact and agreement information.
- **Potential impact:** confidential information may be exposed, customer communication affected and bookings disrupted.
- **Likelihood:** 3, comparatively elevated relative to the other modeled scenarios given the stated condition and safeguards. This is a judgment, not a calculated incident probability.
- **Impact:** 3, because potential compromise involves business-critical services and sensitive records.
- **Current risk:** 3 × 3 = 9 (High).
- **Proposed treatment:** reduce exposure through approved MFA, account recovery procedures and training (A-01).
- **Closure evidence:** verify 5/5 scoped identities meet the approved authentication benchmark, 5/5 staff training, and documented checks. Reassess risk afterward.

A risk can have several contributing gaps. PR.AA-03 and PR.AT-01 both contribute to the same account-compromise risk. That is why 14 gaps map to eight risk scenarios, not 14 separate risks. The crosswalk identifies one primary risk for every confirmed scenario gap without implying that causal relationships are exclusive.

### The eight scenarios in accessible terms

| ID | Why management should care | Score | Proposed treatment direction |
|---|---|---:|---|
| R-01 | Compromised accounts can affect customer data and operations | 9 | Authentication and training |
| R-02 | Unrecorded/unmonitored devices may delay detection and response | 6 | Reconcile inventory and monitor endpoints |
| R-03 | Missing information metadata can lead to mishandling | 4 | Data inventory and classification |
| R-04 | Undefined authority and absent policy can cause inconsistent decisions | 4 | Policy and escalation roles |
| R-05 | Missed provider alerts may prolong service disruption | 6 | Assign notification monitoring |
| R-06 | Incorrect incident decisions/notifications may delay coordinated response | 6 | Incident criteria and notification procedures |
| R-07 | An untested or untrustworthy restore may prolong access loss | 6 | Backup integrity and recovery validation |
| R-08 | Incomplete recovery updates may delay coordination | 4 | Recovery communication process |

### Likelihood, impact and treatment

The project's qualitative 3×3 matrix uses 1–3 for each dimension. Scores 1–2 are Low, 3–4 Moderate, and 6–9 High. A score of 5 is impossible in this matrix. Five High and three Moderate risks resulted; ties are broken using business dependency and available resources, not invented precision.

- **Inherent risk:** risk before considering existing safeguards.
- **Current risk:** risk considering existing safeguards. The register scores this.
- **Residual risk:** remaining risk after further controls are implemented and reassessed. It is **not** measured here; all case risks are open.
- **Mitigate:** reduce likelihood or impact.
- **Accept:** an authorized risk owner agrees to tolerate a defined risk.
- **Transfer/share:** allocate part of exposure to another party through a suitable arrangement; accountability is not automatically eliminated.
- **Avoid:** stop the risk-bearing activity.

**Learning objective:** Defend a score with scenario evidence, explain why the risk matters to a business, and recommend an appropriate response instead of simply labeling something insecure.

## 8. Phase 5 — Plan remediation and measure improvement

**Files:** [action plan](../06-remediation/action-plan.md), [KPI/KRI plan](../06-remediation/kpi-dashboard.md), [executive summary](../07-report/executive-summary.md).

A remediation plan converts risks into actions. It should specify a task, accountable/implementing role, timing, prerequisites, measurable pass criteria and validation evidence. A proposal is not an implemented safeguard. A completed action is not automatically an effective safeguard.

### Why the 30-60-90 plan is ordered the way it is

- First 30 days: address account risk, policy and escalation authority, incident decisions, and backup readiness.
- Days 31–60: expand visibility into endpoints, providers and designated data.
- Days 61–90: improve recovery communication, review indicators and reassess risk.

Governance is a moderate scored risk but is brought forward as an enabler for higher-risk remediation. Numerical scores inform priority, not the entire scheduling decision. Timing assumes hypothetical approval; it is not a real business commitment.

### KPI and KRI examples

| Metric | Current fictional value | Target | How to interpret it |
|---|---:|---:|---|
| MFA coverage (KPI) | 3/5 = 60% | 5/5 = 100% | Proportion meeting local authentication benchmark |
| Missing MFA identities (KRI) | 2 | 0 | Exposure signal, not an incident prediction |
| Hardware inventory coverage (KPI) | 10/13 = 76.9% | 13/13 = 100% | Proportion of modeled hardware recorded |
| Recovery communication (KPI) | 1/3 = 33.3% | 3/3 = 100% | Recovery-update coverage in fictional exercise |

Example: increasing MFA coverage from 60% to 100% is a proposed **40 percentage-point** increase in coverage. It is not a demonstrated 40% reduction in cyber risk. A KPI measures a specific process. A KRI signals a risk exposure or worsening condition. Each needs a clear denominator, frequency and owner.

### What does validation require?

For A-01, collect scoped identity evidence and training completion records, compare to the acceptance criteria, document exceptions, then reassess PR.AA-03, PR.AT-01 and R-01. In a real engagement the risk owner decides how to treat residual risk. In this case, organization-wide improvements remain proposed and there are no real post-treatment metrics.

**Learning objective:** Write a practical recommendation and explain how you would verify it rather than assuming that implementing a tool means the risk is gone.

## 9. Technical lab — understand the Python and the evidence

**Files:** [source code](../08-validation/backup_restore_lab.py), [actual results](../08-validation/lab-results.json), [validation report](../08-validation/validation-report.md).

This is a real test execution in an isolated workspace, not a test of the real business. It demonstrates an integrity verification procedure with three synthetic JSON records. It is a technical example tied to the risk of unusable or untrusted backups, not evidence of actual cloud-service restoration.

### What the code does

| Code section | What it does | Security reasoning |
|---|---|---|
| FIXTURES | Defines fictional booking, invoice and checklist records | Reproducible, non-sensitive test data |
| fingerprint(path) | Reads file bytes and computes SHA-256 | Compare content identity to a trusted reference |
| manifest(directory) | Creates filename-to-hash map | Establish expected set and content |
| compare(directory, expected) | Finds missing, extra and changed files | Detect inconsistency before restoration |
| execute() | Creates fresh temporary directories and runs five cases | Isolate testing from personal or production files |
| Clean restore | Copies only after pre-check accepts the backup | Avoid restoring a known-invalid copy |
| Post-restore comparison and JSON reads | Checks hashes and representative content usability | Validate restored sample data, not merely copy completion |
| main() and --output | Prints JSON; writes a new report if requested; fails exit code if any test fails | Preserve a reproducible evidence artifact and test status |

SHA-256 produces a deterministic digest of the input bytes. The same files should produce the same hashes; a changed file normally produces a different hash. The test assumes a trusted reference manifest, which must itself be protected in a real design. Hash matching does not encrypt data, authorize access, authenticate the backup source on its own, guarantee recovery availability, or establish that all business functions work.

### Five test cases and why they matter

| Test | Scenario | Expected decision |
|---|---|---|
| T-01 | Clean backup matches all three file names and hashes | Accept |
| T-02 | A record is intentionally changed | Reject hash mismatch |
| T-03 | A record is intentionally missing | Reject missing item |
| T-04 | An unexpected file is inserted | Reject unexpected item |
| T-05 | Verified clean backup restored to a fresh folder; hashes and parsed records checked | Accept restored sample |

The machine-generated initial output reports **five of five tests passed**, including three negative tests that passed because invalid backups were correctly rejected. The restore comparison shows all three synthetic files matched. These are sample results, not a company backup success rate. No protected backup, production service, recovery time objective (RTO), recovery point objective (RPO), or actual business operating status was validated.

- **RTO:** target time to restore a service after disruption.
- **RPO:** acceptable data-loss window measured in time.
- Neither has been set for the real business; no lab timing metric is interpreted as either one.

### Run it yourself on Windows

1. Extract the project ZIP and open the inner project directory.
2. Open PowerShell or Windows Terminal in that directory.
3. Run `py --version` (if unavailable, try `python --version`).
4. Run `py .\08-validation\backup_restore_lab.py` (substitute `python` if needed).
5. Read the JSON output. Find the test IDs, passed count, total, manifest and individual details.
6. To create your own evidence file, choose a new name:
   `py .\08-validation\backup_restore_lab.py --output my-lab-results.json`
7. Compare your results with the packaged initial run. Hashes and test verdicts should match; timestamp will differ. Do not overwrite the initial evidence report.

Do not claim you personally performed this lab until you actually reproduce it and understand its mechanics. AI assistance prepared the harness and initial run. Your own rerun, explanation and optional modifications are meaningful demonstrations of learning.

**Learning objective:** Explain what the script verifies, why a negative test passing is good, and why this lab alone cannot close the case's organizational recovery outcome.

## 10. Executive and recruiter communication

An executive summary is not the whole technical report. It tells leadership the scope, relevant result, most important risks, proposed decisions and limitations. A recruiter wants to see you can translate technical evidence into practical risk management.

A concise answer should state that you:
- scoped a **simulated** business environment and distinguished evidence types;
- evaluated 18 selected CSF outcomes and identified 14 simulated gaps, with one evidence follow-up;
- consolidated those gaps into 8 modeled risks and explained the 5 high-rated risks;
- proposed a measurable roadmap with owners, acceptance criteria and KPIs;
- reviewed and, once you rerun it yourself, reproduced the isolated backup-integrity exercise.

Avoid saying "I audited the actual company," "I secured its network," "I achieved 100% NIST compliance," or "I reduced risk by X%." None of those claims has been established. If a recruiter asks how findings were verified, explain the distinction between explicit scenario inputs and the actual independently reproducible lab result.

## 11. Reading and practice order

| Study block | Read | Demonstrate without notes |
|---|---|---|
| 1. Business context and NIST | README, charter, this guide §§1–3 | Define GRC, scope and six Functions |
| 2. Assets and evidence | Inventory, data flow, evidence register, §§4–5 | Reconstruct an inventory record and explain a source limitation |
| 3. Control assessment | CSF profile and synthetic evidence, §6 | Explain ID.AM-01, PR.AA-03 and RC.RP-05 accurately |
| 4. Risk and treatment | Risk register, crosswalk, action plan, §§7–8 | Reproduce R-01 score and explain proposed closure evidence |
| 5. Technical validation | Lab code, results, validation report, §9 | Run it, distinguish positive/negative cases, explain limitations |
| 6. Communicate | Executive summary, interview guide, practice workbook | Give a 60-second pitch and answer unscripted follow-ups |

Complete the [practice workbook](analyst-practice-workbook.md) before presenting the project as hands-on work. See the [publication and interview guide](publishing-and-interview-guide.md) for repository setup and accurate résumé wording.
