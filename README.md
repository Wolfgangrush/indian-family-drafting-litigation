<div align="center">
  <img src="docs/banner.png" width="820"/>
  <p><strong>Draft pleadings before Indian Family Courts and the matrimonial-jurisdiction tier of District Courts — powered by a six-agent pipeline and eight case-type skills.</strong></p>
  <p>Visit the live site: <a href="https://wolfgangrush.github.io">wolfgangrush.github.io</a></p>
</div>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License"/>
  <img src="https://img.shields.io/badge/Claude-Plugin-purple" alt="Claude Plugin"/>
  <img src="https://img.shields.io/badge/Indian_Law-Family_Court-orange" alt="Indian Law — Family Court"/>
  <img src="https://img.shields.io/badge/PRs-Welcome-brightgreen" alt="PRs Welcome"/>
</p>


# indian-family-drafting

> **Open-source Claude-compatible plugin for drafting pleadings before Indian Family Courts and the matrimonial-jurisdiction tier of District Courts.**
>
> Six-agent drafting pipeline · eight family-law case-type skills · personal-law-aware across HMA / SMA / IDA / Parsi / Muslim Personal Law / DV Act / G&W Act / HAMA / JJ Act.
>
> Released under MIT. Open infrastructure for the legal community. No commercial engagement offered through this repository — see Disclaimer below.

> ⚠️ **AI can make mistakes. Always verify the output.**
>
> This software generates assistive drafts and suggestions only. Every legal claim, citation, statute reference, procedural step, deadline calculation, and ground of relief must be independently verified by a qualified human practitioner before filing, advising a client, or relying on the output. The publisher accepts no liability for outputs used without verification.

> ⚠️ **Data visibility & confidentiality:** Case documents you load into a session are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures present in those files. Any `[Petitioner]`, `[Respondent]`, `[Minor-Child-1]`, and similar `[Placeholder]` labels in `case-facts.md` are a **drafting aid**, **not** a privacy control (every agent in the pipeline reads `case-facts.md`). If client confidentiality requires hiding real identifiers from the model, remove or mask client identifiers before loading documents into the case folder — the separate [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository can be used by hand for that as an optional manual step.


## 🚀 Install — wolfgang_rush marketplace

This plugin is part of the [wolfgang_rush plugin family](https://github.com/Wolfgangrush/wolfgang-rush-marketplace) — 14 Indian-court drafting plugins distributed via one Claude Code marketplace.

**Via Claude Code (CLI) — recommended for the plugin family:**

```bash
/plugin marketplace add Wolfgangrush/wolfgang-rush-marketplace
/plugin install indian-family-drafting@wolfgang-rush
```

**Via Claude Desktop:** see the [Installation](#installation) section below for the `.zip` upload flow.

---

---

## Table of contents

1. [What this plugin does](#what-this-plugin-does)
2. [Personal-law coverage](#personal-law-coverage)
3. [Case-type skills (full inventory with statutory authority)](#case-type-skills-full-inventory)
4. [The 6-agent drafting pipeline (what each agent does)](#the-6-agent-drafting-pipeline)
5. [Installation](#installation) — Claude Desktop application
6. [Your first family-law pleading — step-by-step walkthrough](#your-first-family-law-pleading)
7. [The `family-config.md` file — how personal-law and forum customisation works](#the-family-configmd-file)
8. [Data visibility and confidentiality — extra discipline for family-law content](#data-visibility-and-confidentiality--extra-discipline-for-family-law-content)
9. [Why MIT License](#why-mit-license)
10. [Sibling plugins](#sibling-plugins)
11. [Why this exists](#why-this-exists)
12. [Roadmap](#roadmap)
13. [Contributing](#contributing)
14. [Contact](#contact)
15. [Author and brand](#author-and-brand)
16. [Provenance and privilege statement](#provenance-and-privilege-statement)
17. [Disclaimer and Bar Council of India Rule 36 compliance](#disclaimer-and-bar-council-of-india-rule-36-compliance)
18. [License](#license)

---

## What this plugin does

This plugin lets an Indian advocate, sitting inside the Claude Desktop application, point to a case folder on disk and obtain a complete family-law pleading in `.docx` form — Cause Title, Marriage Particulars, Domestic Chronology, Grievance Narrative, Grounds, Prayer, Reconciliation / ADR averment, Verification, Supporting Affidavit, List of Documents, and the accompanying applications (interim maintenance, interim custody, ex parte interim DV-Act orders, mediation reference, etc.) — formatted in the **personal-law-appropriate idiom** sourced from a `family-config.md` file the user places in the case folder.

The pipeline is six agents running in sequence:

1. **Reader** — extracts facts from the case folder into `case-facts.md` with a per-document audit log and identifies annexure candidates. Any `[Petitioner]` / `[Respondent]` / `[Minor-Child-1]` labels used in `case-facts.md` are a drafting aid only, **not** a privacy control — case documents you load and `case-facts.md` are sent to the AI model, which sees real names, numbers, and figures unless you mask them before loading.
2. **Format** — loads the case-type skill template (e.g. `divorce-petition-draft`, `dv-act-application-draft`), reads the user's `family-config.md`, and substitutes the personal-law-specific statutory opening, court designation, applicable-section citations, and verification form into a `format-shell.md` ready for the Drafter.
3. **Drafter** — writes the actual narrative — marriage particulars, domestic chronology, grievance events, Grounds per the case-type structure, Prayer, Reconciliation / ADR averment, Verification, Supporting Affidavit, List of Documents, and any accompanying application that the facts require. Outputs `draft-v1.docx` and `draft-v1.md`.
4. **Verifier** — anti-hallucination firewall. Compares every fact in the draft against the Reader's extracted `case-facts.md`. Flags fabricated dates (marriage / separation / DV-event dates that do not trace), mis-cited sections, orphan annexure markers, unsupported assertions, **hallucinated case citations** (especially headline family-law cases — *Shilpa Sailesh v. Varun Sreenivasan*, *Rajnesh v. Neha*, *Indra Sarma v. V.K.V. Sarma*, *Satish Chander Ahuja v. Sneha Ahuja*, *Gaurav Nagpal v. Sumedha Nagpal*, *Joseph Shine v. Union of India* — whose accompanying year / volume / SCC-page reference is the most-frequently-mis-remembered detail), the *Rajnesh v. Neha* maintenance computation cross-foot, the **personal-law applicability check**, and **Section 7 Family Courts Act jurisdictional sanity**.
5. **Refiner** — applies Verifier flags, polishes language to Family-Court formal register, enforces State-specific Family-Court Rules formatting per the `family-config.md`, strips AI-style markers, and replaces any `[Petitioner]` / `[Respondent]` / `[Minor-Child-1]` drafting placeholders with the real names from `case-facts.md` into the final `.docx` (leaving any identifiers you pre-masked before loading intact).
6. **Overseer** — reads the polished draft with an opposing-counsel lens. Flags weak prayers, contradictory facts, attackable defects in the Grounds, gaps in the chronology, jurisdictional vulnerabilities, maintenance computation weak spots, custody-position vulnerabilities, Section 9 FCA reconciliation-clause omission, DV-Act element check (`domestic relationship` / `shared household` under Sections 2(f) / 2(s) DV Act), and missing limbs of argument.

The output is what an advocate would file before a Family Court / District Court exercising matrimonial jurisdiction. **Not a template. Not a checklist. A pleading.**

---

## Personal-law coverage

India is a multi-personal-law jurisdiction. Family-law matters are governed by the personal law of the parties (Hindu / Muslim / Christian / Parsi / Special Marriage), supplemented by secular statutes (Domestic Violence Act, Section 125 BNSS, Family Courts Act). This plugin supports the full personal-law spectrum:

| Personal law | Statute | Plugin coverage |
|---|---|---|
| **Hindu** (incl. Buddhist, Jain, Sikh) | Hindu Marriage Act 1955 (HMA) | Full — divorce / JS / RCR / nullity / maintenance / custody |
| **Hindu** (adoption, maintenance) | Hindu Adoptions and Maintenance Act 1956 (HAMA) | Full — adoption, Section 18 maintenance |
| **Hindu** (guardianship of minor) | Hindu Minority and Guardianship Act 1956 (HMG Act) | Full — read with the Guardians and Wards Act 1890 |
| **Secular (registered)** | Special Marriage Act 1954 (SMA) | Full — divorce / JS / RCR / nullity / maintenance / custody |
| **Christian** | Indian Divorce Act 1869 (IDA, as amended 2001) + Indian Christian Marriage Act 1872 | Full — divorce / JS / nullity / maintenance |
| **Parsi** | Parsi Marriage and Divorce Act 1936 | Coverage scaffolded — community contribution welcomed for Parsi Chief Matrimonial Court conventions |
| **Muslim (wife's remedy)** | Dissolution of Muslim Marriages Act 1939 | Full — Section 2 grounds for dissolution by the wife |
| **Muslim (husband's talaq)** | Muslim Personal Law (Shariat) Application Act 1937 + Muslim Women (Protection of Rights on Marriage) Act 2019 (governing triple talaq) | Coverage scaffolded |
| **Domestic violence (all women)** | Protection of Women from Domestic Violence Act 2005 | Full — Sections 12, 18–22 reliefs, with post-*Satish Chander Ahuja* shared-household understanding |
| **Maintenance — secular** | Section 125 BNSS 2023 (formerly Section 125 CrPC) | Full — Magistrate / Family Court forum |
| **Senior citizens' maintenance** | Maintenance and Welfare of Parents and Senior Citizens Act 2007 | Coverage scaffolded |
| **Adoption — secular / orphan** | Juvenile Justice (Care and Protection of Children) Act 2015 + Adoption Regulations 2022 + CARA | Full — JJ Act in-country and inter-country adoption |
| **Custody and guardianship — secular** | Guardians and Wards Act 1890 | Full |

The applicable personal law for a given case is declared in the user's `family-config.md`. The Verifier checks the declared personal law against the parties' religion as recorded in `case-facts.md` — a mismatch (e.g. HMA divorce filed where one party is a Muslim) is flagged at Verifier stage and corrected at Refiner.

---

## Case-type skills (full inventory)

The plugin ships **eight case-type skills**, each grounded in the statutory authority below.

### 1. `divorce-petition-draft`

**Statutory authority:** HMA 1955 Section 13 / Section 13B · SMA 1954 Section 27 / Section 28 · IDA 1869 Section 10 / Section 10A · Parsi Marriage and Divorce Act 1936 Section 32 · Dissolution of Muslim Marriages Act 1939 Section 2 (for the Muslim wife) · Muslim Women (Protection of Rights on Marriage) Act 2019 (for triple-talaq cases). **Use case:** dissolution of marriage. **Facts asked for:** parties + religion, marriage particulars, domestic chronology, the ground invoked (cruelty / desertion / adultery / mutual consent / etc.), prior proceedings, financial-disclosure data per *Rajnesh v. Neha*, property and custody position. **Output:** complete divorce petition + Supporting Affidavit + List of Documents + interim-maintenance and interim-custody applications.

### 2. `judicial-separation-draft`

**Statutory authority:** HMA Section 10 / SMA Section 23 / IDA Section 22. **Use case:** judicial separation as a precursor to divorce on the ground of non-resumption-of-cohabitation, or where the petitioner prefers separation over dissolution. **Facts asked for:** same as divorce, on the same grounds.

### 3. `restitution-conjugal-rights-draft`

**Statutory authority:** HMA Section 9 / SMA Section 22 / IDA Section 32. **Use case:** decree directing the respondent to resume cohabitation; commonly filed as a procedural step preceding divorce-after-one-year under HMA Section 13(1A)(ii).

### 4. `nullity-petition-draft`

**Statutory authority:** HMA Section 11 (void) / Section 12 (voidable) · SMA Section 24 / Section 25 · IDA Section 18 / Section 19. **Use case:** declaration that the marriage is void ab initio (bigamy, prohibited consanguinity, ceremony not performed) or voidable (impotence, fraud, force, pregnancy by third party unknown to husband, mental incapacity).

### 5. `maintenance-application-draft`

**Statutory authority:** Section 125 BNSS 2023 · Section 24 HMA · Section 25 HMA · Section 18 HAMA · Section 20 DV Act · Section 36 SMA · Section 37 SMA · Section 36 IDA · Section 23 Maintenance and Welfare of Parents and Senior Citizens Act 2007. **Use case:** the full menu of maintenance remedies — interim, permanent, secular, personal-law-based, DV-Act-based. **Mandatory:** the *Rajnesh v. Neha (2021) 2 SCC 324* affidavit-of-disclosure (income / assets / liabilities / lifestyle / dependants) for both parties.

### 6. `custody-petition-draft`

**Statutory authority:** Guardians and Wards Act 1890 · Hindu Minority and Guardianship Act 1956 (where the child is Hindu). **Use case:** appointment of guardian + custody + visitation + vacation custody + education / medical decision-making authority. **Welfare-of-the-child principle** (*Gaurav Nagpal v. Sumedha Nagpal*) is the paramount consideration. **International parental child-removal:** *Yashita Sahu v. State of Rajasthan* + *Surya Vadanan v. State of Tamil Nadu* parens-patriae framework.

### 7. `dv-act-application-draft`

**Statutory authority:** Protection of Women from Domestic Violence Act 2005 (Sections 12, 18, 19, 20, 21, 22, 23). **Use case:** Protection Order + Residence Order + Monetary Relief + Custody Order + Compensation + ex parte interim orders. **Mandatory pleadings:** Section 2(f) "domestic relationship" + Section 2(s) "shared household" (per post-*Satish Chander Ahuja v. Sneha Ahuja (2021) 1 SCC 414* understanding, which overruled *S.R. Batra*) + Section 3 acts of domestic violence (physical / sexual / verbal / emotional / economic).

### 8. `adoption-petition-draft`

**Statutory authority:** Hindu Adoptions and Maintenance Act 1956 (HAMA, for Hindu adoptive parents + Hindu child) · Juvenile Justice (Care and Protection of Children) Act 2015 (secular, CARA-mediated) · Adoption Regulations 2022 · Hague Convention on Inter-Country Adoption 1993 (India signatory). **Use case:** declaration of validity of adoption (HAMA route — capacity, ceremony, no-consideration discipline) or court-mediated adoption (JJ Act route — CARA process + Child Welfare Committee Section 38 declaration).

### Shared infrastructure skills

- **`_drafting_common`** — anti-pollution rules, drafting-placeholder discipline (noting placeholders are a drafting aid, not a privacy control), AI-style-marker blacklist, citation discipline, personal-law applicability discipline, Family Courts Act Section 9 reconciliation discipline.
- **`_family_pleading_base`** — universal Family-Court / matrimonial-jurisdiction pleading skeleton (Cause Title, Parties, Statutory Opening, Marriage Particulars, Domestic Chronology, Grievance Narrative, Jurisdiction, Prior Proceedings, Grounds, Reconciliation/ADR, Prayer, Verification, Supporting Affidavit, List of Documents, Advocate's Signature, Accompanying Applications) — reads State + personal-law overlay from the user's `family-config.md`.

---

## The 6-agent drafting pipeline

The plugin is built on the **Anthropic Agent SDK** convention — six markdown agent files (`agents/<name>/<name>.md`) with YAML frontmatter declaring `name`, `description`, and `allowed-tools`. Each agent is invoked in sequence on a case folder.

| Agent | What it reads | What it writes | Key family-law specialisation |
|---|---|---|---|
| **`reader`** | Every file in the case folder + the case-type skill's `case-facts-questions.md` | `case-facts.md` with per-document audit log + `annexure-candidates.md` + `missing-laws.md` (halts pipeline if any required statute is missing) | Extracts structured facts; `[Placeholder]` labels in `case-facts.md` are a drafting aid only, not a privacy control (the AI model sees real values unless pre-masked) |
| **`format`** | `case-facts.md` + `family-config.md` + case-type SKILL.md + `_family_pleading_base` | `format-shell.md` — case-type template with personal-law statutory opening, court designation, applicable-section citations, verification form pre-substituted | Personal-law-aware substitution (HMA / SMA / IDA / Parsi / Muslim PL / FCA-1984 / DV Act) |
| **`drafter`** | `case-facts.md` + `format-shell.md` + case-type SKILL.md + `_family_pleading_base` + law PDFs | `draft-v1.md` + `draft-v1.docx` — Main Pleading + Supporting Affidavit + List of Documents + Accompanying Applications | Family-Court formal register, *Rajnesh v. Neha* maintenance framework, Section 9 FCA reconciliation averment, *Satish Chander Ahuja* shared-household understanding |
| **`verifier`** | `draft-v1.md` + `case-facts.md` + `family-config.md` + law PDFs | `verification-report.md` flagging fabrications, mis-citations, orphan markers, unsupported assertions, hallucinated case citations, *Rajnesh v. Neha* computation cross-foot, personal-law applicability check, Section 7 FCA jurisdictional sanity | Citation discipline (the headline family-law cases — *Shilpa Sailesh*, *Indra Sarma*, *Satish Chander Ahuja*, *Rajnesh v. Neha*, *Gaurav Nagpal*, *Joseph Shine* — are the most-mis-remembered by AI) |
| **`refiner`** | `draft-v1.md` + `verification-report.md` + `family-config.md` + `case-facts.md` | `draft-v2.md` + `draft-v2.docx` | Family-Court Rules formatting per State + replaces any `[Placeholder]` drafting labels with real names from `case-facts.md` (preserving pre-masked inputs) |
| **`overseer`** | `draft-v2.md` + `case-facts.md` + `family-config.md` | `opposing-notes.md` + `final-draft.docx` | Opposing-counsel critique with family-law-specific attack vectors: chronology gaps, jurisdiction vulnerabilities, maintenance weak spots, custody attackable points, DV-Act element omissions, Section 9 FCA reconciliation omission |

---

## Installation

This is a Claude-compatible plugin in the Anthropic plugin format, designed to run inside the **Claude Desktop application** (available at <https://claude.ai/download>). The plugin folder location depends on your OS:

| OS | Plugin folder path |
|---|---|
| **macOS** | `~/Library/Application Support/Claude/plugins/` |
| **Windows** | `%APPDATA%\Claude\plugins\` (typically `C:\Users\<you>\AppData\Roaming\Claude\plugins\`) |
| **Linux** | `~/.config/Claude/plugins/` |

Clone the plugin into that folder:

```bash
# macOS / Linux
mkdir -p ~/Library/Application\ Support/Claude/plugins   # adjust per OS table
cd ~/Library/Application\ Support/Claude/plugins
git clone https://github.com/Wolfgangrush/indian-family-drafting-litigation.git indian-family-drafting

# Windows (PowerShell)
mkdir -Force $env:APPDATA\Claude\plugins
cd $env:APPDATA\Claude\plugins
git clone https://github.com/Wolfgangrush/indian-family-drafting-litigation.git indian-family-drafting
```

Restart the Claude Desktop application. The plugin is auto-discovered on the next session start.

### Anthropic Plugin Marketplace (when available)

When the plugin lands on the Anthropic Plugin Marketplace, you will be able to install it from inside the application's plugin browser without `git`. Until then, the manual clone steps above are canonical.

### Verifying the install

In a Claude session, type:

- *"draft divorce"* — triggers `divorce-petition-draft`
- *"draft DV application"* — triggers `dv-act-application-draft`
- *"draft maintenance"* — triggers `maintenance-application-draft`
- *"draft custody"* — triggers `custody-petition-draft`
- *"draft adoption"* — triggers `adoption-petition-draft`
- `/divorce-petition-draft` — explicit slash-invocation

---

## Your first family-law pleading

Suppose you wish to draft a **divorce petition under HMA Section 13(1)(ia)** (cruelty) before the **Family Court at [bench city]**.

### Step 1 — create a case folder

```
~/Desktop/cases/
└── hma-divorce-CASE/
    ├── family-config.md          ← declares HMA + Maharashtra + Family Court [bench city]
    ├── facts/
    │   ├── marriage-cert.pdf
    │   ├── medical-records-cruelty.pdf
    │   ├── police-complaint.pdf
    │   ├── messages.pdf
    │   ├── salary-slip.pdf
    │   └── itr.pdf
    ├── laws/
    │   ├── hindu-marriage-act-1955.pdf
    │   ├── family-courts-act-1984.pdf
    │   └── rajnesh-v-neha-2021.pdf
    └── notes.md
```

### Step 2 — write the `family-config.md`

```yaml
state: "Maharashtra"
court_designation: "IN THE COURT OF THE PRINCIPAL JUDGE, FAMILY COURT AT [PLACE]"
applicable_personal_law: "Hindu Marriage Act 1955"
territorial_jurisdiction_basis: "Section 19(i) HMA — marriage was solemnised within the territorial limits of this Court / Section 19(ii) HMA — respondent resides within these limits"
family_court_rules_reference: "Maharashtra Family Courts Rules 1988"
verification_clause_form: "as prescribed under the Maharashtra Family Courts Rules 1988"
case_type: "divorce"
sub_ground: "cruelty"
```

### Step 3 — open the case folder in Claude

In the Claude Desktop application, point Claude at the case folder using the application's file-browser feature.

### Step 4 — invoke the skill

```
draft divorce
```

The Reader will walk every file, write `case-facts.md` with marriage chronology (optionally using `[Petitioner]` / `[Respondent]` / `[Minor-Child-1]` drafting placeholders, which are a drafting aid and **not** a privacy control), identify EXHIBIT slots, and halt if any required law PDF is missing.

Verify `case-facts.md`. Save.

### Step 5 — continue the pipeline

**Format → Drafter → Verifier → Refiner → Overseer** run in sequence. At the end:

- `draft-v1.docx` — initial draft
- `verification-report.md` — Verifier flags
- `draft-v2.docx` — Refiner output (any `[Petitioner]` / `[Respondent]` drafting placeholders substituted with real names from `case-facts.md`, preserving pre-masked inputs)
- `opposing-notes.md` — Overseer critique
- `final-draft.docx` — for your review

### Step 6 — review, sign, file

Open `final-draft.docx`. Verify every fact. Verify every citation. Verify the Section 9 FCA reconciliation averment. Verify the *Rajnesh v. Neha* affidavit-of-disclosure is attached. Sign. File before the Family Court [bench city] Registry along with the prescribed court fee + the *Rajnesh v. Neha* disclosure affidavits of both parties.

**You are responsible for the pleading. The plugin is responsible for the first draft.**

---

## The `family-config.md` file

The `family-config.md` is how the plugin knows *which personal law* and *which forum* apply to your case. A typical config has fields like:

```yaml
state: "Maharashtra"
court_designation: "IN THE COURT OF THE PRINCIPAL JUDGE, FAMILY COURT AT [PLACE]"
applicable_personal_law: "Hindu Marriage Act 1955"       # HMA / SMA / IDA / Parsi / Muslim_DMMA / etc.
territorial_jurisdiction_basis: "Section 19 HMA — last cohabitation place / petitioner residence / marriage place"
family_court_rules_reference: "Maharashtra Family Courts Rules 1988"
verification_clause_form: "Maharashtra Family Court Rules form"
supporting_affidavit_form: "Maharashtra Family Court Rules Form II"
case_type: "divorce"                  # divorce / judicial-separation / RCR / nullity / maintenance / custody / DV / adoption
sub_ground: "cruelty"                 # case-type-specific ground
forum_class: "FCA_1984_Family_Court"  # vs "District_Court_Matrimonial" (in States without Family Courts)
mediation_clause: "mandatory"          # per Section 9 FCA 1984
```

The Format agent reads this file and pre-substitutes every personal-law-specific and forum-specific value into the case-type template. If your State's Family Court Rules are revised, you edit `family-config.md` — never the plugin source.

---

## Data visibility and confidentiality — extra discipline for family-law content

Family-law cases routinely contain the **most sensitive personal data** the plugin will encounter — minor children's names and DOBs, intimate-partner conduct allegations, mental-health disclosures, financial disclosures of both spouses, religious affiliation, and (in DV Act matters) shared-household particulars including the conduct of the respondent's relatives.

What actually happens with your data (see also `PRIVACY.md` and `_drafting_common`):

1. **Case documents you load are sent to the AI model you use (Claude or Gemini)**, and the model sees real names, numbers, and figures present in those files and in `case-facts.md`. This plugin does not automatically pseudonymise documents or run an offline/local-only firewall.
2. Any `[Petitioner]`, `[Respondent]`, `[Minor-Child-1]`, and similar `[Placeholder]` labels in `case-facts.md` are a **drafting aid**, **not** a privacy control — every agent in the pipeline reads `case-facts.md`.
3. **If confidentiality requires hiding client identifiers from the model**, remove or mask client identifiers before loading documents into the case folder. The separate [pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) repository can be used by hand for that as an optional manual step.
4. **Refiner** replaces any `[Placeholder]` labels with the corresponding values from `case-facts.md` when generating `draft-v2` (leaving any tokens you pre-masked intact).
5. The `.gitignore` excludes case-folder artifacts (`case-facts.*`, `draft-v*.*`, `final-draft.*`, `family-config.md`, `facts/`, etc.) to prevent accidental git commits; it does not prevent transmission to the AI model.

---

## Why MIT License

The plugin is released under the **MIT License**. This was a deliberate choice. The alternatives — and why they were rejected — are below.

### MIT vs the alternatives

| License | Suitable for this plugin? | Reasoning |
|---|---|---|
| **MIT** ✅ chosen | Yes | Permissive · 3-line attribution requirement · zero copyleft · zero patent-grant complexity · compatible with the Anthropic Plugin Marketplace TOS · compatible with adoption by Family-Court advocates, matrimonial chambers, legal-aid clinics handling DV-Act matters, and CARA-recognised adoption agencies · allows a future paid commercial layer to ship under a separate corporate entity without dual-license complexity. |
| **Apache 2.0** | Close second | Adds an explicit patent grant — but Indian procedural drafting content is non-patentable under Section 3(k) of the Patents Act 1970. The patent grant is dead weight; NOTICE-file ceremony adds friction. |
| **GPL-3.0** | ❌ Disqualifying | Copyleft would propagate to the advocate's case folder. The pleading — generated by the plugin from the advocate's case facts — could be argued to be a "derivative work", forcing the pleading itself to be GPL-licensed. **No advocate can ship privileged client material** (and family-law cases contain among the most sensitive privileged material in any legal practice) **under any open-source licence.** Hard structural blocker. |
| **AGPL-3.0** | ❌ Disqualifying | Same problem as GPL-3, plus the network-use clause triggers if anyone integrates the plugin into a SaaS legal-tech product. Blocks all commercial integration. |
| **LGPL-3.0** | ❌ Awkward | Designed for shared libraries, not for plugins that produce derivative documents. |
| **BSD-3-Clause / BSD-2-Clause** | Functionally equivalent to MIT | No practical advantage. MIT is more widely understood. |
| **Unlicense / CC0** | ❌ Forfeits authorship | Drops the copyright assertion. The author loses moral rights under Section 57 Copyright Act 1957. |
| **Creative Commons (any variant)** | ❌ Wrong instrument | CC licences are designed for creative content, not software. |

### One-paragraph rationale

The plugin is released under MIT because Family-Court advocates, matrimonial chambers, legal-aid clinics, and the broader community of advocates handling domestic-violence, maintenance, custody, and adoption matters across India must be able to clone, fork, adapt, and integrate this plugin alongside their privileged client material — which in family-law practice is the most sensitive privileged material an advocate handles — without the licence propagating into their case folders or attaching to the pleadings they file. Only MIT (and equivalently BSD and Apache 2.0) satisfies that constraint. MIT was preferred over Apache 2.0 because the patent-grant language Apache adds carries no practical benefit in the Indian context (procedural drafting content is unpatentable under Section 3(k) of the Patents Act 1970), and MIT's three-line clarity is friendlier to advocates and clinic volunteers who will read the LICENSE file before adopting the plugin.

---

## Sibling plugins

This plugin is one in the **wolfgang_rush** family of Indian legal-drafting plugins. All thirteen siblings ship under the same six-agent pipeline (Reader → Format → Drafter → Verifier → Refiner → Overseer) and the family-of-plugins doctrine — each plugin narrowly scoped to one practice area / forum:

| Plugin | GitHub repo | Scope |
|---|---|---|
| `supreme-court-drafting` | [supreme-court-drafting-litigation](https://github.com/Wolfgangrush/supreme-court-drafting-litigation) | SLPs · Writ Art 32 · Transfer · Review · Curative — Supreme Court of India |
| `indian-hc-drafting` | [indian-hc-drafting-litigation](https://github.com/Wolfgangrush/indian-hc-drafting-litigation) | Pleadings across all 25 Indian High Courts (bench-config-aware) |
| `district-court-drafting` | [district-court-drafting-litigation](https://github.com/Wolfgangrush/district-court-drafting-litigation) | Plaints · WS · CPC applications · BNSS complaints across 25+ States (state-config) |
| `indian-family-drafting` (this) | [indian-family-drafting-litigation](https://github.com/Wolfgangrush/indian-family-drafting-litigation) | HMA · SMA · IDA · matrimonial · custody · DV Act · maintenance · adoption |
| `indian-contracts-drafting` | [indian-contracts-drafting-litigation](https://github.com/Wolfgangrush/indian-contracts-drafting-litigation) | MSA · NDA · employment · lease · sale · GPA · SHA · will · loan · arbitration |
| `indian-banking-drafting` | [indian-banking-drafting-litigation](https://github.com/Wolfgangrush/indian-banking-drafting-litigation) | DRT · SARFAESI · NI Act 138 · IBC §7 / §95 · DRAT |
| `indian-labour-drafting` | [indian-labour-drafting-litigation](https://github.com/Wolfgangrush/indian-labour-drafting-litigation) | ID Act · POSH · PG · EPF · ESI · MW · IESO + State exemplars |
| `indian-property-drafting` | [indian-property-drafting-litigation](https://github.com/Wolfgangrush/indian-property-drafting-litigation) | Gift · Exchange · Release · Trust · Wakf · Easement · Partition · Settlement · Mortgage · TIR |
| `indian-company-drafting` | [indian-company-drafting](https://github.com/Wolfgangrush/indian-company-drafting) | NCLT (241/242 · 245 · 230-232 · 66 · 252 · 213) · NCLAT (421 + 61) · IBC §9 / §10 |
| `indian-tax-drafting` | [indian-tax-drafting](https://github.com/Wolfgangrush/indian-tax-drafting) | Form 35 CIT(A) · Form 36 ITAT · Form 10A · Sec 148A · 263/264 · 271/270A · 144C · 201 · 260A |
| `indian-consumer-drafting` | [indian-consumer-drafting](https://github.com/Wolfgangrush/indian-consumer-drafting) | District / State / NCDRC + medical-negligence + product liability |
| `indian-mact-drafting` | [indian-mact-drafting](https://github.com/Wolfgangrush/indian-mact-drafting) | MV Act 1988 (2019 amended) · Sarla Verma + Pranay Sethi · state-config |
| `indian-ip-drafting` | [indian-ip-drafting](https://github.com/Wolfgangrush/indian-ip-drafting) | Copyright · Trade Marks · Patents · Designs + HC IP Divisions (post-IPAB-abolition) + Anton Piller / John Doe |

Each plugin can be installed independently, each plugin's Rule 36 firewall is narrow and reviewable, each plugin's bench / forum discipline is depth-validated within its scope, and the user installs only what they need.

---

## Why this exists

Family-law practice in India sits at the intersection of multiple personal-law regimes, multiple procedural statutes (Family Courts Act, CPC, BNSS, DV Act, JJ Act), and multiple forum architectures (Family Courts in some States, District Courts in others). Generic AI tools do not understand this matrix; they conflate HMA with SMA, mis-cite headline cases that every senior matrimonial lawyer knows by heart, miss the Section 9 Family Courts Act reconciliation clause, and produce drafts that read superficially correct but fail at the threshold scrutiny of a Family-Court Judge or a District Judge exercising matrimonial jurisdiction.

Family-law is also the practice area where **client confidentiality is most acute** — minor children, intimate-partner conduct, mental-health disclosures, domestic-violence allegations, religion-based grounds. Because case documents loaded into a session are sent to the AI model you use (Claude or Gemini) and the model sees real names, numbers, and figures, advocates handling sensitive matters should remove or mask client identifiers before loading documents if confidentiality requires it (the separate `pseudonymisation-gateway` repository can be used by hand as an optional manual step).

This plugin opens that door. Personal-law regimes and States are supported via `family-config.md`.

---

## Roadmap

- [x] **v0.1.0-alpha (current)** — six-agent pipeline + universal family pleading base + 8 case-type skill scaffolds (divorce / JS / RCR / nullity / maintenance / custody / DV / adoption) + drafting-placeholder discipline + personal-law applicability discipline + Section 9 FCA reconciliation discipline
- [ ] **v0.1.x** — bug fixes, language-register polish, citation-discipline refinements, family-config refinements driven by user feedback
- [ ] **v0.x onward** — case-type coverage deepening across personal-law regimes (HMA / SMA / IDA / Parsi / Muslim Personal Law), State-specific Family-Court Rules calibration, adoption (HAMA + JJ Act + Adoption Regulations 2022) expansion, international parental child-removal scenarios, and senior-citizen maintenance under MWPSC Act 2007 — as the community contributes
- [ ] **v1.0.0** — Stable release with community-validated coverage across all personal-law regimes and all State Family-Court Rules

Per-personal-law and per-State deep validation will arrive in the order advocates contribute. The plugin's family-config architecture means any advocate with regular family-law practice in a given State / personal-law regime can deepen calibration by opening an issue or pull request — no central roadmap is needed to enable that.

---

## Contributing

Advocates with regular family-law practice in any State are invited to contribute:

- State-specific Family Court Rules references
- Personal-law-specific Grounds frames (especially Parsi Chief Matrimonial Court conventions and Muslim Personal Law calibrations)
- DV-Act Domestic Incident Report templates from your State's Protection Officer network
- *Rajnesh v. Neha* affidavit-of-disclosure templates calibrated to your State's Family Court format
- CARA / Adoption Regulations 2022 procedural updates
- Recent High Court / Supreme Court family-law judgments that change the law

Open a GitHub issue with your State + the contribution. Pull requests welcome.

This plugin is open source under MIT.

---

## Contact

All inquiries and feedback via **GitHub Issues** on the project repository.

This project does not have an email contact channel and **does not accept private legal-services inquiries through this repository**. No commercial engagement is offered through this plugin or its repository.

*(Future releases may introduce a commercial layer published under a separate corporate entity — at that point this section will be updated. v0.x.x is open-source-only infrastructure with no commercial channel.)*

---

## Author and brand

This plugin is authored by **Rushikesh R. Mahajan**, Advocate, enrolled with the Bar Council of Maharashtra and Goa, practising before the High Courts of India.

The plugin is published under the **wolfgang_rush** open-source brand — the author's publishing handle for legal-technology infrastructure. All commits to this repository are signed under the wolfgang_rush GitHub identity. The real-identity declaration appears here, and again in `NOTICE.md`, so that the Bar Council Rule 36 accountability mechanism (advocate-as-individual responsibility) is preserved transparently rather than displaced by the publishing handle.

---

## Provenance and privilege statement

See [`NOTICE.md`](./NOTICE.md) for the full provenance and privilege statement.

**In brief:** this plugin contains only public procedural knowledge — Family Court Rules conventions, personal-law statutes (HMA / SMA / IDA / Parsi / Muslim PL), secular statutes (DV Act / Section 125 BNSS / G&W Act / HAMA / HMG Act / FCA 1984 / JJ Act 2015 / MWPSC Act 2007), and generic placeholders. It does **not** contain any specific client matter, communication, document, or personal data.

---

## Compliance posture — Supreme Court e-Committee AI framework

This plugin is **assistive drafting infrastructure**, not autonomous decision-making software. Its operational posture is aligned with the Supreme Court of India e-Committee's stated position on AI in legal work.

> *"AI and digital tools must be used as supportive instruments and should not be allowed to override judicial reasoning."*
>
> — **Justice Rajesh Bindal**, Judge, Supreme Court of India
> [*Judicial Process Re-engineering and Digital Transformation*](https://www.sci.gov.in/press-release-dated-april-12-2026/) conference, 11–12 April 2026
> Organised by the Supreme Court e-Committee in collaboration with the Department of Justice, Government of India.
> ([Coverage — Law Trend](https://lawtrend.in/ai-must-not-replace-judicial-reasoning-warns-supreme-court-justice-rajesh-bindal/))

The same posture underpins the Supreme Court's own AI infrastructure for the judiciary:

- **[SUPACE](https://www.drishtiias.com/daily-news-analysis/ai-portal-supace)** — *Supreme Court Portal for Assistance in Court Efficiency.* AI-enabled assistive tool launched on 6 April 2021 by then-CJI S.A. Bobde. Provides legal research, fact extraction, document review, and drafting assistance to judges and legal researchers. **By design, SUPACE is not a decision-making system** — it processes facts and surfaces them to the human user. The Supreme Court has recommended adoption across all Indian High Courts.

- **[SUVAS](https://www.drishtijudiciary.com/current-affairs/supreme-court-vidhik-anuvaad-software-suvas)** — *Supreme Court Vidhik Anuvaad Software.* AI-powered translation tool launched in November 2019 by then-CJI S.A. Bobde. Translates judicial documents, orders, and judgments between English and ten Indian regional languages.

### What this plugin does — and does not — do under that framework

**Does:**

- Generate structural skeletons of pleadings, drawing on public statutes, schedule forms, and court rules.
- Run a six-agent assistive pipeline (Reader → Formatter → Drafter → Verifier → Refiner → Overseer) over the user's case facts.
- Surface citations, procedural anchors, and bench-specific conventions for advocate review.

**Does NOT:**

- Generate final filings autonomously.
- Substitute for advocate professional judgment.
- Replace human verification.
- Operate without an enrolled advocate retaining full professional responsibility.

**Every draft produced through this plugin must be advocate-owned and human-verified before filing.** The enrolled advocate using this plugin retains full professional responsibility under the Advocates Act 1961 and the Bar Council of India Rules, including verification of facts, accuracy of citations, correctness of legal grounds, propriety of the prayer, and signature on every pleading filed.

This is the same standard the Supreme Court itself applies to its own AI infrastructure (SUPACE / SUVAS): **AI as supportive instrument, never as decision-maker.**

---

## Disclaimer and Bar Council of India Rule 36 compliance

This plugin is **open-source infrastructure released free of cost** under the MIT licence.

**This plugin:**

- Does **not** constitute legal advice.
- Does **not** create an advocate-client relationship between the author and any user.
- Does **not** solicit professional work from any user, group, or audience.
- Does **not** advertise the professional services of the author or any advocate.
- Does **not** offer paid legal services, paid consultations, or commercial legal engagements through this repository or any associated channel.

**It is:**

- A drafting aid for use by **enrolled advocates** who retain full professional responsibility for every pleading produced.
- A reference implementation of open-source legal-tech infrastructure for Indian family-law practice.
- Released under the Bar Council of India Rules, Part VI, Chapter II, Section IV, **Rule 36**.

**Every advocate using this plugin is reminded:** the advocate retains full professional responsibility for the verification of facts, the accuracy of citations, the correctness of legal grounds, the propriety of the prayer, and the signature on every pleading filed. AI-generated drafting output is **starting material, not a finished pleading**.

---

## License

**MIT.** See [`LICENSE`](./LICENSE) for the full text.

Copyright (c) 2026 Rushikesh R. Mahajan (publishing as wolfgang_rush). Authored by Rushikesh R. Mahajan, Advocate, publishing under the wolfgang_rush open-source brand.
