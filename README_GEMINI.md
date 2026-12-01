# 🇮🇳 Indian Family Law Drafting — Gemini CLI Port

> The same `indian-family-drafting` pipeline you know, now invokable from Gemini CLI. **Same 6-agent pipeline. Same canonical agent specs. Same filing-grade output. Different LLM brain.**

**Version:** Gemini port 2026-05-24 · **License:** MIT · **Publisher:** wolfgang_rush

---

## What this port adds

```
indian-family-drafting/
├── .claude-plugin/                  ← Claude plugin manifest (unchanged)
├── agents/                          ← Canonical 6-agent specs (unchanged · single source of truth)
├── skills/ (personal-law-regime templates)                   ← case-type templates (unchanged)
├── .gemini/                         ← NEW
│   └── commands/
│       ├── reader.toml · format.toml · drafter.toml
│       ├── verifier.toml · refiner.toml · overseer.toml
│       └── pipeline.toml             ← runs all 6 sequentially
├── GEMINI.md                        ← NEW · auto-loaded context
└── README_GEMINI.md                 ← NEW · this file
```

Each Gemini command reads its canonical spec from `agents/<name>/<name>.md` via shell injection at call time — `.md` files remain the single source of truth.

---

## Install — 5 steps

### Step 1 — Install Gemini CLI

Requires Node.js 20+ ([download](https://nodejs.org/)).

```bash
npm install -g @google/gemini-cli
gemini --version
```

### Step 2 — Set your API key

Get one from [Google AI Studio](https://aistudio.google.com/apikey).

**For client work → enable PAID billing first** (free tier sends prompts into training).

```bash
echo 'export GEMINI_API_KEY="paste-your-key-here"' >> ~/.zshrc
source ~/.zshrc
```

### Step 3 — Install Python & pandoc dependencies

`pair_md_to_docx.sh` requires `pandoc`, `python3`, and `python-docx`:

```bash
# Install pandoc (macOS: brew install pandoc; Debian/Ubuntu: sudo apt install pandoc)
pip install -r requirements.txt
```

### Step 4 — Prepare your case folder

```
<case-folder>/
├── family-config.md                 ← advocate-supplied (required)
├── laws/                            ← put required statute PDFs here
└── facts/
    └── <documents>.pdf              ← case documents
```

### Step 5 — Launch Gemini CLI from the plugin folder

Set `CLAUDE_PLUGIN_ROOT` to the plugin repository root so `${CLAUDE_PLUGIN_ROOT}/skills/...` paths in canonical specs resolve:

```bash
cd "indian-family-drafting"
export CLAUDE_PLUGIN_ROOT="$PWD"
gemini
```

Gemini auto-loads `GEMINI.md` + all 7 slash commands.

---

## Use — the 7 commands

| Command | Stage | Output |
|---|---|---|
| `/reader <folder>` | 1 | `case-facts.md` (`case-facts.docx` via `pair_md_to_docx.sh`) |
| `/format <folder>` | 2 | `format-shell.md` (`format-shell.docx` via `pair_md_to_docx.sh`) |
| `/drafter <folder>` | 3 | `draft-v1.md` + `draft-v1.docx` |
| `/verifier <folder>` | 4 | `verification-report.md` (`verification-report.docx` via `pair_md_to_docx.sh`; reads `draft-v1.md`) |
| `/refiner <folder>` | 5 | `draft-v2.md` + `draft-v2.docx` (reads `draft-v1.md`) |
| `/overseer <folder>` | 6 | `opposing-notes.md` + `opposing-notes.docx` + `final-draft.md` + `final-draft.docx` (reads `draft-v2.md`) |
| `/pipeline <folder>` | all | runs 6 sequentially |

---

## Privacy

- Case documents you load are sent to the AI model you use (Gemini or Claude), and the model sees real names, numbers, and figures.
- `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control.
- If confidentiality requires it, remove or mask client identifiers before loading documents (the separate `pseudonymisation-gateway` repository can be used by hand as an optional manual step).
- ✅ **Gemini paid tier** → templates, study, public-record / consented matters
- ✅ **Local Ollama** (via parent `ailawfirm-india` CLI) → real client matters under BCI Rule 17
- ❌ **Gemini free tier** → never for client work
- ❌ **Any cloud LLM** for client data without consent + DPA → breach of BCI Rule 17 + Advocates Act §35

---

## Forum support

**Forum:** Family Courts / matrimonial-jurisdiction tier of District Courts

**Case types covered:** Divorce (Hindu Marriage Act 1955 / Special Marriage Act 1954 / Indian Divorce Act 1869 / Muslim Personal Law / Parsi Marriage and Divorce Act 1936) · Maintenance · Custody · Restitution of Conjugal Rights · Judicial Separation · Nullity · Domestic Violence Act 2005 protection order · Section 125 CrPC / Section 144 BNSS maintenance · Adoption (HAMA 1956 / JJ Act 2015)

---

## What this port does NOT do

- Does **NOT** modify any existing file in the plugin
- Does **NOT** replace the Claude port
- Does **NOT** invent its own agent specs (reads canonical `.md` at call time)
- Does **NOT** route around BCI Rule 17 / DPDP Act 2023

---

## ⚖️ Compliance

Same Supreme Court e-Committee alignment as the Claude port: *"AI and digital tools must be used as supportive instruments and should not be allowed to override judicial reasoning."* — Justice Rajesh Bindal, April 2026.

Every draft must be advocate-owned and human-verified before filing.

---

## ⚠️ Third-party CLI tools — user assumes all risk

The publisher does NOT recommend Gemini CLI specifically, receives no compensation from Google, and verifies no claims about Gemini's privacy posture. Use of this Gemini port is at your own risk under MIT license + Google's Gemini API terms.

---

`चलिए शुरू करें · Let's begin.` 🙏
