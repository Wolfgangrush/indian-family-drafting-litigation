# Privacy Policy

The wolfgang_rush plugin family — including this plugin — operates under a single, canonical privacy policy maintained at the publisher's marketplace repository.

**Canonical Privacy Policy:**
https://github.com/Wolfgangrush/wolfgang-rush-marketplace/blob/main/PRIVACY.md

Please refer to that document for the authoritative statement on data collection (none), data flow (local execution + Anthropic Claude API only), source-code transparency (MIT licensed, fully open), and professional-confidentiality considerations for advocates and law-firm users.

---

**Plain summary** (non-binding — the canonical document linked above governs):

1. This plugin does not collect, store, or transmit any user data to the Publisher.
2. The plugin runs locally inside your AI client installation (Claude Code, Claude Desktop, or Gemini CLI).
3. **Model data visibility:** Case documents you load into a session are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures present in those files (for Claude, per Anthropic's Privacy Policy: https://www.anthropic.com/legal/privacy).
4. `[Petitioner]`, `[Respondent]`, `[Minor-Child-1]`, and similar `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control — the model sees the real values from your case documents and `case-facts.md`.
5. Users handling privileged client material should remove or mask client identifiers before loading documents if confidentiality requires it (the separate `pseudonymisation-gateway` repository can be used by hand for that as an optional manual step), consistent with Section 132 of the Bharatiya Sakshya Adhiniyam 2023 / Section 126 of the Indian Evidence Act 1872 and applicable bar-council confidentiality rules.
6. The Publisher operates no server, telemetry, analytics service, or data-collection infrastructure of any kind in connection with this plugin.

---

**Publisher:** Rushikesh R. Mahajan, publishing as wolfgang_rush
**Contact:** advrushikeshravindramahajan@gmail.com
**License:** MIT (see LICENSE in this repository)
