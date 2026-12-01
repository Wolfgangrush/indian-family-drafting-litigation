"""Unit tests for skills/_family_pleading_base/fix_docx_tables.py."""
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

BASE_SKILL_DIR = (
    Path(__file__).resolve().parents[1] / "skills" / "_family_pleading_base"
)
if str(BASE_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_SKILL_DIR))

import fix_docx_tables  # noqa: E402


def _populate_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    for col_idx, text in enumerate(headers):
        table.rows[0].cells[col_idx].text = text
    for row_idx, row_vals in enumerate(rows, start=1):
        for col_idx, text in enumerate(row_vals):
            table.rows[row_idx].cells[col_idx].text = text
    return table


def test_fix_docx_tables_applies_profiles_and_header_formatting(tmp_path, monkeypatch):
    in_path = tmp_path / "input.docx"
    out_path = tmp_path / "output.docx"

    doc = Document()
    _populate_table(
        doc,
        ["Sr.No", "Annx", "Particulars", "Date", "Pgs"],
        [["1", "A", "Marriage Certificate", "2020-01-15", "1-2"]],
    )
    _populate_table(
        doc,
        ["Dates", "Events"],
        [["2020-01-15", "Marriage solemnised"]],
    )
    _populate_table(
        doc,
        ["C1", "C2", "C3", "C4", "C5", "C6"],
        [["a", "b", "c", "d", "e", "f"]],
    )
    doc.save(str(in_path))

    monkeypatch.setattr(
        sys, "argv", ["fix_docx_tables.py", str(in_path), str(out_path)]
    )
    fix_docx_tables.main()

    assert out_path.exists()
    fixed = Document(str(out_path))
    assert len(fixed.tables) == 3

    # 5-column profile: 8 / 8 / 60 / 14 / 10
    t5 = fixed.tables[0]
    tbl_layout = t5._tbl.tblPr.find(qn("w:tblLayout"))
    assert tbl_layout is not None
    assert tbl_layout.get(qn("w:type")) == "fixed"

    expected_t5_twips = [
        str(int(fix_docx_tables.USABLE_WIDTH_CM * pct / 100 * 567))
        for pct in fix_docx_tables.PROFILES[5]
    ]
    actual_t5_twips = [
        gc.get(qn("w:w")) for gc in t5._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol"))
    ]
    assert actual_t5_twips == expected_t5_twips

    for cell in t5.rows[0].cells:
        assert cell.vertical_alignment == WD_ALIGN_VERTICAL.CENTER
        assert cell.paragraphs[0].alignment == WD_ALIGN_PARAGRAPH.CENTER
        assert cell.paragraphs[0].runs[0].bold is True

    # 2-column profile: 18 / 82
    t2 = fixed.tables[1]
    expected_t2_twips = [
        str(int(fix_docx_tables.USABLE_WIDTH_CM * pct / 100 * 567))
        for pct in fix_docx_tables.PROFILES[2]
    ]
    actual_t2_twips = [
        gc.get(qn("w:w")) for gc in t2._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol"))
    ]
    assert actual_t2_twips == expected_t2_twips

    # 6-column fallback: 6 equal columns
    t6 = fixed.tables[2]
    assert len(t6._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol"))) == 6
