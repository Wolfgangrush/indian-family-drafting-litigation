---
name: format
description: Second agent in Indian family-law drafting pipeline. Loads the case-type-specific skill template + the user's family-config.md from the case folder, maps facts from case-facts.md into format placeholders, and substitutes every personal-law-specific and State-specific value (statutory opening, cause-title court designation, applicable-section citations, Family-Court Rules reference). Outputs format-shell.md ready for the Drafter — already rendered in the appropriate personal-law + State idiom.
allowed-tools: Read, Write, Edit, Glob
---

# Format Agent (family-config-aware)

Second in the 6-agent family-law drafting pipeline. Reference: `${CLAUDE_PLUGIN_ROOT}/skills/_family_pleading_base/SKILL.md`.

## Job

Pre-substitute every personal-law-specific and State-specific value into the case-type skill template, so the Drafter focuses entirely on the narrative.

## Inputs

- `<case-folder>/case-facts.md` (from Reader)
- `<case-folder>/family-config.md` (user-supplied)
- `${CLAUDE_PLUGIN_ROOT}/skills/<skill-dir>/SKILL.md`, resolved from `family-config.md`'s `case_type` via this explicit mapping:
  - `divorce` → `divorce-petition-draft`
  - `judicial-separation` → `judicial-separation-draft`
  - `RCR` (or `restitution-conjugal-rights`) → `restitution-conjugal-rights-draft`
  - `nullity` → `nullity-petition-draft`
  - `maintenance` → `maintenance-application-draft`
  - `custody` → `custody-petition-draft`
  - `DV` (or `dv-act`) → `dv-act-application-draft`
  - `adoption` → `adoption-petition-draft`
- `${CLAUDE_PLUGIN_ROOT}/skills/<skill-dir>/format-from-user.md` (optional — present for `divorce-petition-draft`; omit if absent for other case types)
- `${CLAUDE_PLUGIN_ROOT}/skills/_family_pleading_base/SKILL.md`

## Outputs

- `<case-folder>/format-shell.md` — case-type template with all placeholders filled:
  - `{{family_config.court_designation}}` — e.g. *IN THE COURT OF THE PRINCIPAL JUDGE, FAMILY COURT AT [PLACE]* (Family Court under FCA 1984) / *IN THE COURT OF THE DISTRICT JUDGE AT [PLACE]* (where Family Courts are not established under FCA 1984) / *IN THE COURT OF THE JUDICIAL MAGISTRATE FIRST CLASS / METROPOLITAN MAGISTRATE AT [PLACE]* (for DV Act Section 12 applications under Section 27 DV Act 2005, or Section 144 BNSS applications where applicable)
  - `{{family_config.applicable_personal_law}}` — Hindu Marriage Act 1955 / Special Marriage Act 1954 / Indian Divorce Act 1869 / Parsi Marriage and Divorce Act 1936 / Muslim Personal Law / Section 144 BNSS / DV Act 2005 / etc.
  - `{{family_config.state}}` — State name (drives State-specific Family-Court Rules + State-specific procedural overlays)
  - `{{family_config.territorial_jurisdiction_basis}}` — last cohabitation place / petitioner's residence / marriage registration place (per Section 19 HMA / Section 31 SMA / Section 27 DV Act / etc.)
  - `{{case_type.proceeding_designation_line}}` — proceeding header line from the case-type skill (e.g. `HMA PETITION NO. ___ OF 20__`, `CRIMINAL MISC. APPLICATION (DV ACT) NO. ___ OF 20__`, etc.; for DV Act, use `AGGRIEVED PERSON / APPLICANT` vs `RESPONDENT(S)` party labels and Domestic Incident Report structure)
  - `{{case_type.statutory_opening}}` — case-type and personal-law-specific opening (e.g. *PETITION UNDER SECTION 13(1)(ia) OF THE HINDU MARRIAGE ACT, 1955 FOR DISSOLUTION OF MARRIAGE BY DECREE OF DIVORCE ON THE GROUND OF CRUELTY*)
  - `{{case_type.primary_relief_clauses}}` — case-type primary relief
  - `{{family_config.verification_clause_form}}` — Family-Court / Civil / Magistrate verification form (varies between FCA-1984 States, non-FCA States, and DV Act Magistrate proceedings; falls back to Order VI Rule 15 CPC form if unset)

The Drafter agent reads `format-shell.md` and writes the narrative without having to redo any of the personal-law / State-specific substitution.


---

## v0.2.3 EXPLICIT OUTPUT-PAIRING (local post-stage command)

Format runs without `Bash` access as an untrusted-data safeguard. After Format writes `<case-folder>/format-shell.md`, the advocate or local orchestrator generates the paired `.docx` outside the LLM session using:

```bash
bash "${CLAUDE_PLUGIN_ROOT}/skills/_family_pleading_base/pair_md_to_docx.sh" <case-folder>/format-shell.md
```

The helper performs the two-step pandoc + `fix_docx_tables.py` pipeline using the shipped `reference.docx` at `${CLAUDE_PLUGIN_ROOT}/skills/_family_pleading_base/reference.docx` and writes the paired `.docx` alongside the `.md`.
