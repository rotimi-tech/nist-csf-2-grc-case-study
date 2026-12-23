# GitHub publishing and interview preparation

## Recommended repository identity

- Repository name: `nist-csf-2-grc-case-study`
- Description: NIST CSF 2.0 educational GRC case study: scoped assessment, evidence mapping, risk register, 30-60-90-day roadmap and reproducible backup-integrity lab.
- Keep it private while you review the final files. The user reports permission to use the company's name and publish sanitized results, but the simulation disclaimer is mandatory and the owner should review the actual public copy. If that review is unavailable, anonymize the business association before public release.

## Before publishing

Complete the [analyst field guide](analyst-field-guide.md) and [practice workbook](analyst-practice-workbook.md) to prepare for evidence-based interview discussion.

1. Read the root README, executive summary and [publication checklist](../publication-checklist.md).
2. Review all synthetic assumptions and risk rationales. Verify that the counts make sense and that no details are presented as real company findings.
3. Independently run the [Python lab](../08-validation/backup_restore_lab.py) and explain its five tests. The packaged harness and initial run were prepared with AI assistance; personally review and reproduce it before presenting hands-on ownership.
4. Verify no secrets, personal customer data, private evidence, identifiable technical weaknesses or unrelated files are staged. Keep generated personal test outputs private if unnecessary.
5. Create an empty private GitHub repository and upload/commit the extracted project folder's CONTENTS, not the ZIP file or a second outer directory. The root README should open directly.
6. Review the final repository and obtain owner approval for the actual sanitized copy. Publish only once approved or appropriately anonymized. Pin it to your GitHub profile.

Official upload guidance: https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github

Optional local Git workflow (after creating an empty repository; replace the placeholder with your repository URL):

```bash
git init -b main
git status
git add .
git diff --cached --stat
git commit -m "Add NIST CSF 2.0 simulated GRC case study"
git remote add origin <YOUR-GITHUB-REPOSITORY-URL>
git push -u origin main
```

Never commit secrets or private company records. Do not publish until reviewed.

## Résumé bullets (use after reviewing and understanding the deliverables)

**NIST CSF 2.0 Cybersecurity Risk Assessment | Simulated GRC Case Study**
- Developed a scoped NIST CSF 2.0 simulated assessment across 18 selected outcomes and six functions, documenting a 13-endpoint asset model, evidence register, and Current/Target Organizational Profiles.
- Mapped 14 simulated control gaps to eight business-risk scenarios, prioritized five high-rated risks using a documented qualitative 3×3 methodology, and proposed a measurable 30-60-90-day treatment plan.

After you personally run, review and can explain the validation exercise, an additional technical bullet may be appropriate:
- Reproduced an isolated Python backup-recovery validation with five passing test cases, including altered/missing/unexpected file rejection and SHA-256 verification of three restored synthetic records.

Do not claim that the exercise secured the actual company, that you performed a real audit, reduced its risk, or tested production controls. Use the simulation label explicitly.

## 60-second interview pitch (after your own review)

"I built a small-business GRC portfolio case study inspired by an event-planning company. I scoped the fictional environment, identified the assets and information, and evaluated 18 selected NIST CSF 2.0 outcomes across all six functions. I separated gaps from unknowns, mapped 14 simulated gaps to eight business risks rather than treating every gap as a distinct risk, and used a documented likelihood-impact matrix to prioritize remediation. I proposed a 30-60-90-day roadmap with owners, acceptance criteria and KPIs. I also reviewed and reproduced a local backup integrity lab using synthetic data to understand how evidence can support control validation. This is an educational simulation, not a claim about the real company's cybersecurity posture."

## Interview questions to master

1. Why NIST CSF 2.0? Explain its outcome-oriented nature and applicability across organizations.
2. What is a Current Profile versus Target Profile? Contrast a fictional current practice with a proposed desired outcome.
3. Why can 14 gaps map to eight risks? Explain multiple conditions contributing to a common scenario.
4. How are likelihood and impact scored? Explain relative judgment, evidence limitations, and why the local 3×3 rubric is not mandated by NIST.
5. How do you treat missing evidence? Keep a result not assessed rather than assert control failure.
6. What is the difference between current and residual risk? Explain how post-treatment validation informs reassessment.
7. Why was R-01 ranked highest? Link the synthetic identity and training evidence to business consequences.
8. What did the backup lab prove? Explain trusted manifest, negative tests, restore integrity, usable sample data and unsupported real-system claims.

Your ability to answer these without reading the report is the project's most important recruiting outcome.
