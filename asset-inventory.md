# Asset, service and information inventory — synthetic baseline

**Version:** 0.2 | **Date:** December 19, 2026  
**Scope:** Illustrative environment only. Counts are assumptions, not observed hardware or account inventory.

## Workforce model

| Scenario role | Quantity |
|---|---:|
| Owner / creative director | 1 |
| Event coordinators | 2 |
| Operations staff | 2 |
| **Total modeled personnel** | **5** |

## Hardware: 13 endpoints

Counts are a fictional grouping of 4 laptops, 1 desktop, 5 smartphones and 3 tablets. Actual business device counts, ownership, operating systems and security settings are unknown. Individual modeled IDs provide traceability for later scenario tests without real serial numbers or identifiers.

| Asset group | Modeled item IDs | Qty | Business use | Criticality (scenario) | Responsible role | Source |
|---|---|---:|---|---|---|---|
| HW-01 | LAP-01–LAP-04 | 4 | Proposals, coordination and file access | High — planning work | Coordinators | SYN-001 |
| HW-02 | DESK-01 | 1 | Administrative work and records | High — bookings/records | Owner | SYN-001 |
| HW-03 | MOB-01–MOB-05 | 5 | Customer and team communications | High — timely inquiries | Owner/coordinators | SYN-001 |
| HW-04 | TAB-01–TAB-03 | 3 | Event checklists and on-site reference | Medium — alternative devices modeled | Operations | SYN-001 |
| **Total** | | **13** | | | | |

## Systems, services and suppliers: seven modeled groupings

Actual technology vendor, account configuration, provider agreements and ownership details are unknown. The website's existence is public; its management architecture is not verified. The following are system categories only.

| Asset ID | Modeled service/system | Use | Dependency | Criticality (scenario) | Responsible role | Source |
|---|---|---|---|---|---|---|
| SYS-01 | Website / consultation touchpoint | Public inquiries | Illustrative hosting provider | Medium — intake alternative assumed | Owner | PUB-003 for page existence; SYN-002 for technical model |
| SYS-02 | Business messaging/social channel | Customer inquiries and communication | Illustrative messaging provider | High — inquiry continuity | Coordinators | SYN-002; REP-001 unverified channel |
| SYS-03 | Business email | Agreements and correspondence | Illustrative email provider | High — client/vendor communications | Owner | SYN-002 |
| SYS-04 | Scheduling and booking tool | Event schedule and milestones | Illustrative calendar service | High — scheduling continuity | Coordinators | SYN-002 |
| SYS-05 | Cloud file storage | Quotes, contracts and working files | Illustrative cloud provider | High — business records | Owner | SYN-002 |
| SYS-06 | Invoicing / external payment processing | Invoice and payment-status tracking | Illustrative billing/payment provider | High — cash flow and payment integrity | Owner | SYN-002 |
| SYS-07 | Business network access | Connect modeled endpoints to cloud services | Illustrative connectivity provider | High — operations access | Owner | SYN-002 |

## Information inventory

Proposed classification scheme: **Public** (intended for release); **Internal** (routine non-public operations); **Confidential** (access limited to authorized staff); **Restricted** (high-sensitivity data; additional protection and minimal collection). All data descriptions are synthetic; no real client data was accessed.

| Data ID | Information type | Classification | Modeled location | Business impact of loss/exposure | Source |
|---|---|---|---|---|---|
| DATA-01 | Public event portfolio and promotional content | Public | SYS-01, SYS-02 | Reputational or marketing disruption | PUB-002 for public portfolio; SYN-002 for locations |
| DATA-02 | Customer names, contact details and inquiry notes | Confidential | SYS-02, SYS-03, SYS-05 | Privacy harm, lost communications | SYN-002 |
| DATA-03 | Event date, venue, requirements, theme and logistics | Confidential | SYS-04, SYS-05 | Scheduling errors or service disruption | SYN-002 |
| DATA-04 | Quotes, invoices, contracts and payment status | Confidential | SYS-03, SYS-05, SYS-06 | Financial/contractual disruption | SYN-002 |
| DATA-05 | Supplier contacts, event checklists and operational notes | Internal | SYS-03, SYS-04, SYS-05 | Coordination delays | SYN-002 |
| DATA-06 | Credentials, recovery secrets and authentication tokens | Restricted | Account/provider security mechanisms | Account compromise | SYN-002 |

Scenario constraint: payment card entry and processing, if applicable in the model, are handled by a third-party processor. The fictional business retains only invoice/payment status data, not raw card numbers. This is a modeling decision, not a claim about the actual company's payment handling.

## NIST CSF 2.0 candidate mapping

| Outcome ID | Outcome focus (paraphrased) | How this artifact supports assessment |
|---|---|---|
| ID.AM-01 | Hardware inventory | Modeled devices and identifiers |
| ID.AM-02 | Software, services and system inventory | Seven modeled system/service groupings |
| ID.AM-04 | Supplier-provided service inventory | Illustrative service dependencies |
| ID.AM-05 | Asset prioritization | Preliminary criticality and rationale |
| ID.AM-07 | Data inventory | Information classes, storage categories, owners and potential impact |

An analyst-created inventory is an assessment artifact, not proof that a business maintains an inventory or achieves a CSF outcome. Scenario status requires a separate control assessment.
