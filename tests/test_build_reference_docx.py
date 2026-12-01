"""Unit tests for skills/_family_pleading_base/build_reference_docx.py."""
import sys
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

BASE_SKILL_DIR = (
    Path(__file__).resolve().parents[1] / "skills" / "_family_pleading_base"
)
if str(BASE_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_SKILL_DIR))

import build_reference_docx  # noqa: E402


def test_build_reference_docx_creates_valid_family_court_template(tmp_path, monkeypatch):
    out_path = tmp_path / "reference.docx"
    monkeypatch.setattr(build_reference_docx, "OUT_PATH", out_path)

    build_reference_docx.main()

    assert out_path.exists()
    assert out_path.stat().st_size > 0

    doc = Document(str(out_path))
    section = doc.sections[0]
    assert abs(section.page_width - Cm(21.0)) < 10000
    assert abs(section.page_height - Cm(29.7)) < 10000
    assert abs(section.left_margin - Cm(4.0)) < 10000
    assert abs(section.right_margin - Cm(2.5)) < 10000

    assert doc.styles["Normal"].font.name == "Times New Roman"
    assert doc.styles["Normal"].font.size == Pt(14)
    assert doc.styles["Heading 1"].font.bold is True
    assert doc.styles["Heading 2"].font.bold is True
    assert doc.styles["Heading 2"].font.underline is True

    h2_rpr = doc.styles["Heading 2"].element.find(qn("w:rPr"))
    assert h2_rpr is not None
    assert h2_rpr.find(qn("w:spacing")) is not None

    header_xml = section.header.paragraphs[0]._p.xml
    assert "PAGE" in header_xml

    para_texts = [p.text for p in doc.paragraphs]
    assert any("FAMILY COURT" in text for text in para_texts)
    assert any("Bharatiya Sakshya Adhiniyam 2023" in text for text in para_texts)
    assert not any("HIGH COURT OF JUDICATURE AT BOMBAY" in text for text in para_texts)
    assert not any("Indian Evidence Act 1872" in text for text in para_texts)
