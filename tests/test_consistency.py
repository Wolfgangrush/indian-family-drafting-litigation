"""Schema, link, legal-consistency, and safety tests for the plugin."""
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

CASE_TYPE_SKILLS = [
    "divorce-petition-draft",
    "judicial-separation-draft",
    "restitution-conjugal-rights-draft",
    "nullity-petition-draft",
    "maintenance-application-draft",
    "custody-petition-draft",
    "dv-act-application-draft",
    "adoption-petition-draft",
]

AGENTS = ["reader", "format", "drafter", "verifier", "refiner", "overseer"]


def _parse_frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    assert match, "Missing YAML frontmatter"
    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            fields[key.strip()] = val.strip()
    return fields


def test_plugin_json_schema_and_changelog_version_sync():
    plugin_json = json.loads(
        (REPO_ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
    )
    for key in ("name", "version", "description", "license", "repository"):
        assert key in plugin_json and isinstance(plugin_json[key], str)

    changelog = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    match = re.search(r"^## \[([^\]]+)\]", changelog, re.MULTILINE)
    assert match is not None
    assert plugin_json["version"] == match.group(1)


def test_agents_frontmatter_and_tool_permissions():
    for agent in AGENTS:
        path = REPO_ROOT / "agents" / agent / f"{agent}.md"
        assert path.exists(), f"Missing agent spec: {path}"
        fm = _parse_frontmatter(path.read_text(encoding="utf-8"))
        assert fm.get("name") == agent
        assert fm.get("description")
        tools = {t.strip() for t in fm.get("allowed-tools", "").split(",") if t.strip()}
        assert "Read" in tools
        if agent in ("reader", "format"):
            assert "Write" in tools
            assert "Edit" in tools
        if agent in ("reader", "format", "verifier"):
            assert "Bash" not in tools


def test_overseer_documents_final_draft_md_before_pairing():
    overseer = (REPO_ROOT / "agents" / "overseer" / "overseer.md").read_text(
        encoding="utf-8"
    )
    assert "final-draft.md" in overseer.split("## Outputs")[1].split("## v0.2.3")[0]


def test_format_and_reader_paths_and_placeholders_consistent():
    fmt = (REPO_ROOT / "agents" / "format" / "format.md").read_text(encoding="utf-8")
    reader = (REPO_ROOT / "agents" / "reader" / "reader.md").read_text(
        encoding="utf-8"
    )
    base = (REPO_ROOT / "skills" / "_family_pleading_base" / "SKILL.md").read_text(
        encoding="utf-8"
    )

    assert "case-facts-questions.md" not in reader
    for skill_dir in CASE_TYPE_SKILLS:
        assert skill_dir in fmt
        assert (REPO_ROOT / "skills" / skill_dir / "SKILL.md").exists()

    assert "{{family_config.territorial_jurisdiction}}" not in fmt
    assert "{{family_config.territorial_jurisdiction_basis}}" in fmt
    assert "{{case_type.relief_clause}}" not in fmt
    assert "{{case_type.primary_relief_clauses}}" in fmt
    assert "{{case_type.verification_form}}" not in fmt
    assert "{{family_config.verification_clause_form}}" in fmt
    assert "{{case_type.statutory_opening_clause}}" not in base
    assert "{{case_type.statutory_opening}}" in base


def test_all_case_type_skills_define_required_metadata_keys():
    required_keys = (
        "case_type_line:",
        "case_short_code:",
        "proceeding_designation_line:",
        "statutory_opening:",
        "grounds_structure:",
        "primary_relief_clauses:",
    )
    for skill_dir in CASE_TYPE_SKILLS:
        text = (REPO_ROOT / "skills" / skill_dir / "SKILL.md").read_text(
            encoding="utf-8"
        )
        yaml_match = re.search(r"```yaml\n(.*?)\n```", text, re.DOTALL)
        assert yaml_match is not None, f"Missing yaml metadata block in {skill_dir}"
        yaml_block = yaml_match.group(1)
        for key in required_keys:
            assert key in yaml_block, f"{key} missing in {skill_dir}"
        assert '" | "' not in yaml_block


def test_bnss_maintenance_section_is_144_not_125():
    targets = [
        REPO_ROOT / "PRIVACY.md",
        REPO_ROOT / "NOTICE.md",
        REPO_ROOT / ".claude-plugin" / "plugin.json",
    ]
    targets.extend((REPO_ROOT / "agents").rglob("*.md"))
    targets.extend((REPO_ROOT / "skills").rglob("*.md"))

    bad_pattern = re.compile(
        r"Section[ _]125(?:_BNSS| BNSS| of the Bharatiya Nagarik Suraksha Sanhita)",
        re.IGNORECASE,
    )
    for path in targets:
        text = path.read_text(encoding="utf-8")
        assert not bad_pattern.search(text), f"Wrong BNSS maintenance section in {path}"


def test_no_false_privacy_firewall_claims():
    targets = [
        REPO_ROOT / "PRIVACY.md",
        REPO_ROOT / "NOTICE.md",
    ]
    targets.extend((REPO_ROOT / "agents").rglob("*.md"))
    targets.extend((REPO_ROOT / "skills").rglob("*.md"))

    forbidden = (
        "desanitize()",
        "underlying AI runtime never holds",
        "underlying AI model never holds",
        "never leaves your machine",
        "cloud LLM vendors never see",
    )
    for path in targets:
        text = path.read_text(encoding="utf-8")
        for phrase in forbidden:
            assert phrase not in text, f"False privacy claim {phrase!r} in {path}"


def test_gitignore_covers_case_artifacts():
    gitignore = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in (
        "final-draft.docx",
        "final-draft.md",
        "case-facts.docx",
        "format-shell.docx",
        "verification-report.docx",
        "opposing-notes.docx",
        "annexure-candidates.md",
        "missing-laws.md",
        "family-config.md",
        "facts/",
    ):
        assert pattern in gitignore, f"Missing {pattern} in .gitignore"
