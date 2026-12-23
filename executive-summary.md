# Executive summary — NIST CSF 2.0 case study

**Prepared by:** Rotimi Olayinka Jr. | **Version:** 1.0  
**Assessment type:** Educational simulation with one independently reproducible isolated-lab demonstration.

## Purpose and scope

This student portfolio case applies NIST CSF 2.0 to a fictional five-person event-planning operating environment inspired by public business information. The model includes 13 endpoints, seven system/service groups and six information types. Public business context is separately sourced; internal records, control states, organizational roles and risk scenarios are invented instructional inputs. No live security assessment, production access, company incident, client record or real-company remediation is represented.

## Results at a glance

| Assessment result | Count |
|---|---:|
| Selected NIST CSF outcomes across six functions | 18 |
| Achieved against local scenario benchmark | 3 |
| Partially achieved against local scenario benchmark | 9 |
| Not achieved against local scenario benchmark | 5 |
| Not assessed (additional evidence needed) | 1 |
| Simulated gaps linked to risk scenarios | 14 |
| Modeled risks | 8 |
| High-rated / moderate-rated / low-rated | 5 / 3 / 0 |

These figures describe the deliberately limited case scope, not verified company compliance or maturity. The 3×3 qualitative method is a project-specific rating rubric. No numerical risk-reduction percentage is asserted.

## Management priorities (modeled)

The highest scored scenario is **R-01 — account compromise (9/9)** because the local authentication benchmark is met by only three of five modeled identities and awareness coverage is incomplete. Four additional high risks (6/9) involve endpoint visibility, provider monitoring, incident response and backup recovery. These issues could interrupt bookings, expose confidential information or delay restoration in the fictional operating environment.

The proposed treatment roadmap prioritizes authentication/training, governance, incident procedures and backup verification within 30 days; endpoint, third-party and data visibility within 60 days; recovery communication and reassessment within 90 days of hypothetical approval. Recommended indicators provide denominators, local targets, review cadence and linked actions.

## Actual lab validation (separate from case assumptions)

LAB-001 ran a reproducible, isolated Python exercise using three synthetic JSON records. Five of five tests passed, including clean integrity verification, rejection of altered/missing/unexpected files, and successful restore with all three files matching their trusted SHA-256 reference fingerprints and readable contents. This validates only the lab procedure, not actual business recoverability, system uptime or the real company's controls. See our [validation report](../08-validation/validation-report.md).

## Decision and next steps

The modeled business owner should approve the action plan and assign resources, then validate implementation against agreed acceptance criteria and re-evaluate residual risk. Every scenario risk remains open, no reduction has been measured, and RC.RP-05 remains unassessed at business-scope level. Ongoing review should maintain already-achieved scoped practices and update the profile as evidence changes.

## Deliverables and references

- [Assessment charter](../01-scope/assessment-charter.md)
- [Asset inventory](../02-inventory/asset-inventory.md)
- [Evidence register](../03-evidence/evidence-register.md)
- [Current and Target Profile](../04-assessment/csf-profile.md)
- [Risk register and matrix](../05-risks/risk-register.md)
- [Remediation roadmap](../06-remediation/action-plan.md)
- [KPI plan](../06-remediation/kpi-dashboard.md)
- [Actual isolated validation exercise](../08-validation/validation-report.md)
- [Official NIST references](../references.md)

The case and lab are educational, point-in-time and scoped; no certification, statutory compliance determination, or audit opinion is implied.
