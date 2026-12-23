# Evidence and scenario-input register

**Version:** 1.0 | **Date:** December 22, 2026  
**Status:** Discovery context, synthetic inventory/control fixtures and isolated lab evidence documented; no actual internal company controls assessed.

| ID | Type | Source / method | Observation or scenario input | Limitations |
|---|---|---|---|---|
| PUB-001 | Public context, reviewed 2026-12-19 | Business [About](https://yettyluxuryevents.com/about) page | Public site describes luxury event design/planning and mentions weddings, ceremonies, celebrations, corporate events and showers. | Marketing description, not evidence of internal controls or operational processes. |
| PUB-002 | Public context, reviewed 2026-12-19 | Business [Portfolio](https://yettyluxuryevents.com/portfolio) page | Portfolio categories include weddings, birthdays, intimate events, floral artistry and drape styling. | Public business context only. |
| PUB-003 | Public context, reviewed 2026-12-19 | Business [Contact](https://yettyluxuryevents.com/contact-us) page | Public contact page offers a consultation touchpoint. | Does not establish how inquiries are routed, platform settings or security posture. |
| REP-001 | Analyst-reported, 2026-12-19 | Discovery answers | Reports laptops, desktops, phones and tablets; believes communication occurs through direct messaging. | No device list, application inventory or configuration evidence reviewed. |
| REP-002 | Analyst-reported, 2026-12-19 | Discovery answers | Reports permission from the owner for limited assessment and public use of the name and sanitized results. | No direct sign-off reviewed; final public version should be reviewed; no live testing planned. |
| SYN-001 | Synthetic scenario input, 2026-12-19 | Analyst-designed case model | Five modeled personnel and thirteen modeled endpoints (4 laptops, 1 desktop, 5 phones, 3 tablets). | Invented for educational use; not an actual inventory. |
| SYN-002 | Synthetic scenario input, 2026-12-19 | Analyst-designed inventory and data-flow model | Seven illustrative service/system categories and six information types, with proposed classification and criticality. | Not observed services, data, dependencies or actual controls. |

| SYN-003 | Synthetic control fixture, 2026-12-22 | [Governance baseline](simulated-control-evidence.md#syn-003--illustrative-governance-baseline) | Fictional roles, policy state and risk-rating procedure | No real governance documents reviewed |
| SYN-004 | Synthetic control fixture, 2026-12-22 | [Legacy inventory baseline](simulated-control-evidence.md#syn-004--illustrative-legacy-asset-registers) | Pre-assessment fictional hardware, service and data register coverage | Not an actual asset register |
| SYN-005 | Synthetic control fixture, 2026-12-22 | [Authentication and training](simulated-control-evidence.md#syn-005--illustrative-authentication-and-training-baseline) | Five fictional staff identities and training states | No real credentials or configuration examined |
| SYN-006 | Synthetic control fixture, 2026-12-22 | [Backup baseline](simulated-control-evidence.md#syn-006--illustrative-backup-baseline) | Fictional backup job and protection conditions, no restore test | No actual backup jobs or restores tested |
| SYN-007 | Synthetic control fixture, 2026-12-22 | [Detection baseline](simulated-control-evidence.md#syn-007--illustrative-detection-baseline) | Fictional provider and endpoint monitoring and declaration criteria | No monitoring logs reviewed |
| SYN-008 | Synthetic tabletop fixture, 2026-12-22 | [Response worksheet](simulated-control-evidence.md#syn-008--illustrative-incident-response-tabletop-worksheet) | Three stipulated fictional reports and response steps | No actual tabletop or incident was conducted |
| SYN-009 | Synthetic tabletop fixture, 2026-12-22 | [Recovery worksheet](simulated-control-evidence.md#syn-009--illustrative-recovery-tabletop-worksheet) | Stipulated fictional recovery decision and communication steps; no technical restore | No actual tabletop or restore was conducted |

| LAB-001 | Actual isolated lab execution, UTC 2026-12-23T01:23:25.147064+00:00 | [Validation report](../08-validation/validation-report.md) and [machine-generated results](../08-validation/lab-results.json) | Five scripted tests passed; three synthetic records restored with matching SHA-256 fingerprints and readable sample contents | No real business systems, backup accounts, data, recovery timing or operating status tested; no case control status changed |

## Evidence usage

Every later assessment row must reference a relevant scenario input, public context or lab artifact. Public business context is not evidence that a security outcome is achieved. A simulated control state must be explicitly written as a fictional test input and traceable to a synthetic fixture. Actual lab evidence, if added, describes only the analyst-controlled lab. Never create fake company screenshots, signed documents, scan results, or interview statements.

## Status

- Public sources reviewed: 3
- Analyst-reported discovery records: 2
- Synthetic scenario inputs: 9 (2 environment inputs, 7 control/tabletop fixtures)
- Actual internal company control evidence: 0
- Actual company security findings: 0
- Isolated lab evidence records: 1 (5 of 5 scripted tests passed; no company tests conducted)

These counts describe the project evidence index, not a risk score or completeness claim.
