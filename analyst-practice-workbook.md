# Analyst practice workbook — demonstrate your understanding

**Version:** 1.1  
Use this after reading the [field guide](analyst-field-guide.md). This is a self-study worksheet, not proof that the portfolio author has personally completed the exercises. Answer in your own words before opening the answer key.

## Exercise 1 — Reconstruct the business context

1. Name three business workflows that depend on reliable technology.
2. Identify two examples of confidential information and one example of restricted information from the fictional data inventory.
3. Explain why the public business website cannot verify the company's internal cybersecurity posture.
4. Write two in-scope and two out-of-scope items for this simulated assessment.

## Exercise 2 — Framework fluency

1. List the six NIST CSF 2.0 Functions and describe each without reading the profile.
2. Interpret PR.AA-03: identify its Function, Category and purpose.
3. Explain the difference between the Current and Target Profiles.
4. Why are the project's Achieved, Partial, Not achieved and Not assessed statuses not CSF Tiers?
5. Does a complete analyst-created inventory establish that the modeled organization maintains an inventory? Why or why not?

## Exercise 3 — Evidence and control assessment

1. Read SYN-004, count the legacy hardware records, identify the three missing device IDs and calculate coverage.
2. Decide the status of ID.AM-01 against its scoped benchmark and explain the decision.
3. Read SYN-005. Calculate MFA and training coverage for the five scoped identities. What exact gap does each reveal?
4. Why is MFA a case-selected implementation benchmark rather than the literal universal requirement of PR.AA-03?
5. Read SYN-009. Explain why RC.RP-05 is not assessed; identify what additional evidence would resolve that limitation.
6. Reconcile 3 achieved, 9 partial, 5 not achieved, 1 not assessed. How many selected outcomes, confirmed scenario gaps, and follow-ups are there?

## Exercise 4 — Risk analysis and business impact

1. Read R-01. In a single sentence identify the event, condition and business consequence.
2. Calculate 3×3 and use the project rubric to classify the result. Explain why the inputs are qualitative estimates.
3. Choose R-02 or R-07. Explain its existing safeguards, exposure, impact and proposed treatment from the register.
4. Explain why PR.AA-03 and PR.AT-01 map to the same primary risk instead of two separate risks.
5. Compare current, inherent and residual risk. Which did the risk register estimate? Which has not been measured?
6. Given a risk with L=2 and I=2, calculate its score and severity. If after verified treatment its L becomes 1 and its I remains 2, calculate the hypothetical residual score. Why must the reduced likelihood be supported by evidence?
7. Name one possible reason to prioritize a moderate risk before a high risk.

## Exercise 5 — Design a control action and KPI

1. Starting from R-01, find its action ID, target milestone, owner/roles and acceptance criteria.
2. Explain the difference between a KPI and KRI using MFA coverage and missing identities.
3. Calculate the difference between 60% coverage and the 100% target in percentage points. Is this a measured risk reduction?
4. Write a closure test for the proposed hardware inventory action. Include scope, expected count and evidence for recurring review.
5. Explain why a recommendation to enable MFA does not establish that the control was implemented or effective.

## Exercise 6 — Personally rerun LAB-001

Follow the step-by-step instructions in the [field guide](analyst-field-guide.md#9-technical-lab--understand-the-python-and-the-evidence). Run the script from the project root using Python 3 and save a new local result with the optional --output flag.

Before running, predict which cases should be accepted or rejected:

| Test | My prediction | My observed result |
|---|---|---|
| T-01 clean backup | | |
| T-02 altered record | | |
| T-03 missing record | | |
| T-04 unexpected record | | |
| T-05 verified sample restore | | |

Then answer:
1. What does fingerprint(path) compute?
2. Why compare both file names and hashes?
3. Why do T-02, T-03 and T-04 count as passing tests even though their backups are rejected?
4. What is the trusted-manifest assumption?
5. Why does parsing restored JSON provide more information than merely reporting that copy operations completed?
6. What can you say from the results, and what would be an overclaim?

Do not submit any real customer data, credentials, or production evidence.

## Interview drill — answer without a script

1. Walk me through your GRC project from business scope to risk treatment in 60 seconds.
2. Tell me about a risk you rated high and why you selected that rating.
3. What would you do if a stakeholder cannot supply adequate evidence?
4. How did you connect a framework outcome to an actual risk and recommendation?
5. How would you know an organization has actually reduced risk?
6. What did you test technically, and what did you explicitly not test?
7. If the business had limited budget, how would you decide which remediation to perform first?
8. What did you learn that you could apply as a junior GRC analyst?

## Answer key and self-check

### Exercise 1

1. Examples: customer inquiries, event scheduling, invoice/payment-status tracking, vendor coordination, event execution.
2. Confidential: customer contact details; event logistics; quotes/contracts/payment status. Restricted: authentication secrets.
3. It provides publicly visible business context, not device/settings/records evidence.
4. In scope: fictional systems and selected NIST outcomes. Out of scope: live security testing, real customer data, full certification or statutory compliance determination.

### Exercise 2

1. Govern (risk direction, duties and policy); Identify (assets and risks); Protect (safeguards); Detect (find adverse events); Respond (handle incidents); Recover (restore and communicate).
2. Protect, Identity Management/Authentication and Access Control; authentication outcome.
3. Supported current practices versus desired outcomes and targets for the scoped environment.
4. Status labels are project-specific outcome evaluations. NIST Tiers characterize rigor of risk governance and management, not this status rubric.
5. No. The analyst inventory defines the reference population. The legacy fictional register is separate evidence used to assess maintenance.

### Exercise 3

1. Ten of thirteen; missing MOB-04, MOB-05 and TAB-03; 76.9% (rounded).
2. Partially achieved because only ten devices are recorded against the thirteen-device target.
3. MFA 3/5 = 60%, two missing; awareness 4/5 = 80%, one missing.
4. The NIST outcome concerns authentication. MFA is the chosen risk-appropriate local benchmark for the five scoped identities.
5. The evidence is a discussion-only recovery scenario, not a business-scope restore/operating status test. A scope-matched technical recovery and validation would be needed.
6. 18 selected outcomes, 14 confirmed simulated gaps (9+5), 1 follow-up and 3 achieved.

### Exercise 4

1. Example: because two identities lack the selected MFA measure and training coverage is incomplete, credential compromise could expose sensitive customer information or disrupt communications and bookings.
2. 9, High. The exposure and severity judgments are relative to fictional evidence, not empirical probabilities/losses.
3. R-02: partial inventory but no scoped endpoint monitoring; elevated detection/response risk; score 6; reconcile hardware and monitor. R-07: daily fictional backup creation and restricted access, but restore testing is absent and the tabletop omitted integrity verification; score 6; establish protected backup process and validate restoration.
4. Both contribute to one common account-compromise consequence; separate primary risks are not required for each gap.
5. Inherent before safeguards; current with existing safeguards (estimated); residual after additional controls and reassessment (not measured).
6. 2×2=4 Moderate; hypothetical 1×2=2 Low. Evidence must show the treatment actually lowered likelihood; otherwise this remains a prediction or proposed target.
7. Governance responsibility/policy may be an enabling dependency for a high-risk response process; low effort can also justify earlier action.

### Exercise 5

1. A-01, Day 30, owner/coordinators; 5/5 approved MFA, 5/5 training, checks and recovery procedures.
2. KPI = performance/coverage achieved; KRI = signal of exposure or worsening condition. A missing-identity count is an exposure signal.
3. 40 percentage points. Not a measured reduction in risk, and the change is only a proposed target.
4. Reconcile inventory against the 13-device model, confirm 13/13 entries and roles, inspect a documented recurring reconciliation record and exceptions.
5. A proposal is not implementation. Evidence of configuration and scope-matched validation is needed before changing assessment status or residual risk.

### Exercise 6

- Expected outcomes: T-01 accept; T-02 reject altered file; T-03 reject missing file; T-04 reject unexpected file; T-05 accept verified restore.
1. SHA-256 digest of file bytes.
2. Hash matching alone can omit missing or extra file coverage; set comparisons and digest checks catch different inconsistencies.
3. The correct expected behavior was rejection, so correctly rejecting the bad backup is a successful test.
4. The manifest is treated as a trustworthy baseline in the lab; authentication/protection of it is outside scope.
5. Content checks confirm representative synthetic records are readable and equal to intended data, in addition to hash matching.
6. You can report the actual isolated lab execution you personally reproduced and its results. You cannot conclude that actual company systems, all backups, full recovery, resilience, or real-world risk reduction have been verified.

## Personal reflection — fill in after the exercises

Write 1–2 sentences per prompt using examples you genuinely understand. Do not present these prompts as completed learning until you have answered them.

- The most important GRC concept I learned:
- One place where I learned that evidence limitations change a conclusion:
- One example of connecting a technical issue to business impact:
- A case-specific rating decision I can justify:
- One KPI, how it is calculated and why it matters:
- What I personally reproduced in the lab and what I observed:
- One weakness in my own assessment methodology and a way to improve it:
- How I would apply this workflow in a real, authorized internship engagement:

## Readiness checklist

- [ ] I can explain the six CSF Functions and the chosen scope.
- [ ] I can trace a gap from evidence through outcome status, risk and action.
- [ ] I can calculate and defend the risk score, including uncertainty.
- [ ] I understand the difference between a proposed action and measured improvement.
- [ ] I personally ran the isolated lab, reviewed its output, and can explain the negative tests.
- [ ] I can communicate the project honestly as a simulation and explain its limitations.
- [ ] I can give the interview pitch without reading a script.

Only check items you have personally demonstrated.
