"""Integration tests for skills/_family_pleading_base/pair_md_to_docx.sh."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from docx import Document
from docx.oxml.ns import qn

BASE_SKILL_DIR = (
    Path(__file__).resolve().parents[1] / "skills" / "_family_pleading_base"
)
PAIR_SCRIPT = BASE_SKILL_DIR / "pair_md_to_docx.sh"

if str(BASE_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_SKILL_DIR))

import build_reference_docx  # noqa: E402


def _make_ref_docx(tmp_path, monkeypatch):
    ref_path = tmp_path / "reference.docx"
    monkeypatch.setattr(build_reference_docx, "OUT_PATH", ref_path)
    build_reference_docx.main()
    return ref_path


def test_pair_md_to_docx_requires_input_argument():
    res = subprocess.run(
        ["bash", str(PAIR_SCRIPT)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 1
    assert "Usage:" in res.stderr


def test_pair_md_to_docx_fails_on_missing_markdown(tmp_path, monkeypatch):
    ref_docx = _make_ref_docx(tmp_path, monkeypatch)
    missing_md = tmp_path / "does-not-exist.md"

    res = subprocess.run(
        ["bash", str(PAIR_SCRIPT), str(missing_md), str(ref_docx)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 2
    assert "input markdown not found" in res.stderr


def test_pair_md_to_docx_fails_on_missing_reference_docx(tmp_path):
    sample_md = tmp_path / "sample.md"
    sample_md.write_text("# Test\n\nBody.\n", encoding="utf-8")
    missing_ref = tmp_path / "missing-ref.docx"

    res = subprocess.run(
        ["bash", str(PAIR_SCRIPT), str(sample_md), str(missing_ref)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 2
    assert "reference.docx not found" in res.stderr


@pytest.mark.skipif(shutil.which("pandoc") is None, reason="pandoc not installed")
def test_pair_md_to_docx_converts_markdown_and_fixes_tables(tmp_path, monkeypatch):
    ref_docx = _make_ref_docx(tmp_path, monkeypatch)
    sample_md = tmp_path / "draft.md"
    out_docx = tmp_path / "draft.docx"
    sample_md.write_text(
        "# IN THE COURT OF THE PRINCIPAL JUDGE, FAMILY COURT\n\n"
        "## I N D E X\n\n"
        "| Sr.No | Annx | Particulars | Date | Pgs |\n"
        "|---|---|---|---|---|\n"
        "| 1 | A | Marriage Certificate | 2020-01-15 | 1-2 |\n",
        encoding="utf-8",
    )

    res = subprocess.run(
        ["bash", str(PAIR_SCRIPT), str(sample_md), str(ref_docx), str(out_docx)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, res.stderr
    assert out_docx.exists()

    doc = Document(str(out_docx))
    assert len(doc.tables) == 1
    tbl_layout = doc.tables[0]._tbl.tblPr.find(qn("w:tblLayout"))
    assert tbl_layout is not None
    assert tbl_layout.get(qn("w:type")) == "fixed"
