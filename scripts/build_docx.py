#!/usr/bin/env python3
"""Compile HCMUE K49 SPNC Proposal drafts into unified Markdown and formatted DOCX."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

REPO_ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT_DIR = REPO_ROOT / "manuscript"
DIST_DIR = REPO_ROOT / "dist"

INPUT_FILES = [
    ("frontmatter", MANUSCRIPT_DIR / "00-frontmatter.md", False),
    ("chapter1", MANUSCRIPT_DIR / "01-introduction.md", True),
    ("chapter2", MANUSCRIPT_DIR / "02-literature-review.md", True),
    ("chapter3", MANUSCRIPT_DIR / "03-methodology-outline.md", True),
    ("references", MANUSCRIPT_DIR / "06-references.md", True),
]

OUT_MD = DIST_DIR / "SPNC_Group2_Ch1_Ch2_Draft.md"
OUT_DOCX = DIST_DIR / "SPNC_Group2_Ch1_Ch2_Draft.docx"

INLINE_TOKEN_RE = re.compile(
    r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[[^\]]+\]\([^)]+\))"
)


def set_cell_shading(cell, fill_hex: str) -> None:
    """Apply background shading to a Word table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    tc_pr.append(shd)


def set_cell_margins(cell, top: int = 80, bottom: int = 80, left: int = 110, right: int = 110) -> None:
    """Set cell padding in dxa (twips)."""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def style_run(run, font_name: str = "Times New Roman", size_pt: float = 12.0,
              bold: bool | None = None, italic: bool | None = None,
              color: RGBColor = RGBColor(0, 0, 0)) -> None:
    """Apply consistent font styling to a docx Run."""
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.color.rgb = color
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def add_inline_runs(paragraph, text: str, font_name: str = "Times New Roman",
                    size_pt: float = 12.0, base_bold: bool = False,
                    base_italic: bool = False) -> None:
    """Parse Markdown inline formatting (**bold**, *italic*, `code`, [text](url)) into runs."""
    pos = 0
    for match in INLINE_TOKEN_RE.finditer(text):
        if match.start() > pos:
            plain = text[pos:match.start()]
            r = paragraph.add_run(plain)
            style_run(r, font_name, size_pt, bold=base_bold, italic=base_italic)
        token = match.group(0)
        if token.startswith("**") and token.endswith("**"):
            r = paragraph.add_run(token[2:-2])
            style_run(r, font_name, size_pt, bold=True, italic=base_italic)
        elif token.startswith("*") and token.endswith("*"):
            r = paragraph.add_run(token[1:-1])
            style_run(r, font_name, size_pt, bold=base_bold, italic=True)
        elif token.startswith("`") and token.endswith("`"):
            r = paragraph.add_run(token[1:-1])
            style_run(r, "Courier New", max(size_pt - 1.0, 9.5), bold=base_bold, italic=base_italic)
        elif token.startswith("["):
            m_link = re.match(r"\[([^\]]+)\]\(([^)]+)\)", token)
            label = m_link.group(1) if m_link else token
            r = paragraph.add_run(label)
            style_run(r, font_name, size_pt, bold=base_bold, italic=base_italic)
        pos = match.end()
    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        style_run(r, font_name, size_pt, bold=base_bold, italic=base_italic)


def configure_document(doc: Document) -> None:
    """Configure margins and default Normal style (Times New Roman 12pt, 1.5 spacing)."""
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    pf = normal.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)


def add_apa_heading(doc: Document, level: int, text: str) -> None:
    """Add an APA 7th formatted heading."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.keep_with_next = True
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf.space_before = Pt(12)
        pf.space_after = Pt(10)
        add_inline_runs(p, text, size_pt=13.0, base_bold=True)
    elif level == 2:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(10)
        pf.space_after = Pt(6)
        add_inline_runs(p, text, size_pt=12.0, base_bold=True)
    elif level == 3:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(8)
        pf.space_after = Pt(4)
        add_inline_runs(p, text, size_pt=12.0, base_bold=True, base_italic=True)
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.left_indent = Inches(0.25)
        pf.space_before = Pt(6)
        pf.space_after = Pt(4)
        add_inline_runs(p, text, size_pt=12.0, base_bold=True)


def parse_table_row(line: str) -> list[str]:
    """Split a Markdown table row into stripped cell strings."""
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def is_separator_row(cells: Iterable[str]) -> bool:
    """Return True if a parsed Markdown table row is a |---|---| separator."""
    return all(bool(re.fullmatch(r":?-{2,}:?", c.replace(" ", ""))) for c in cells)


def add_markdown_table(doc: Document, table_lines: list[str]) -> None:
    """Convert Markdown table lines into a formatted Word table."""
    parsed_rows = [parse_table_row(line) for line in table_lines]
    rows = [r for r in parsed_rows if not is_separator_row(r)]
    if not rows:
        return
    num_cols = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=num_cols)
    table.style = "Table Grid"
    for r_idx, row_data in enumerate(rows):
        for c_idx in range(num_cols):
            cell = table.cell(r_idx, c_idx)
            cell.text = ""
            set_cell_margins(cell)
            if r_idx == 0:
                set_cell_shading(cell, "EAEAEA")
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            text = row_data[c_idx] if c_idx < len(row_data) else ""
            add_inline_runs(p, text, size_pt=10.5, base_bold=(r_idx == 0))
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)


def add_schematic_box(doc: Document, lang: str, code_lines: list[str]) -> None:
    """Render a Mermaid or code block as a clean shaded callout box."""
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    cell = table.cell(0, 0)
    cell.text = ""
    set_cell_shading(cell, "F5F7FA")
    set_cell_margins(cell, top=120, bottom=120, left=160, right=160)

    title_p = cell.paragraphs[0]
    title_p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    title_p.paragraph_format.space_after = Pt(4)
    label = (
        "Conceptual Framework Schematic (Mermaid Diagram Specification)"
        if lang.lower() == "mermaid"
        else f"Schematic Block ({lang or 'text'})"
    )
    r_title = title_p.add_run(label)
    style_run(r_title, "Times New Roman", 11.0, bold=True, italic=True)

    for line in code_lines:
        p = cell.add_paragraph()
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(line)
        style_run(r, "Courier New", 9.0)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)


def render_markdown_section(doc: Document, md_text: str, is_references: bool = False) -> None:
    """Render a Markdown document section into python-docx blocks."""
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped or stripped == "---":
            i += 1
            continue

        # Code / Mermaid fence
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # skip closing fence
            add_schematic_box(doc, lang, code_lines)
            continue

        # Markdown table
        if stripped.startswith("|") and "|" in stripped[1:]:
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            add_markdown_table(doc, table_lines)
            continue

        # Headings
        m_head = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if m_head:
            level = len(m_head.group(1))
            add_apa_heading(doc, level, m_head.group(2).strip())
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            quote_parts = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_parts.append(lines[i].strip().lstrip(">").strip())
                i += 1
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            p.paragraph_format.space_after = Pt(6)
            add_inline_runs(p, " ".join(quote_parts), size_pt=11.5, base_italic=True)
            continue

        # Bulleted list
        m_bullet = re.match(r"^(\s*)[-*]\s+(.+)$", line)
        if m_bullet:
            indent_level = len(m_bullet.group(1)) // 2
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.35 + indent_level * 0.25)
            p.paragraph_format.first_line_indent = Inches(-0.15)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            p.paragraph_format.space_after = Pt(3)
            bullet_text = m_bullet.group(2).strip()
            bullet_text = re.sub(r"^\[ \]\s*", "☐ ", bullet_text)
            add_inline_runs(p, f"•  {bullet_text}", size_pt=12.0)
            i += 1
            continue

        # Numbered list
        m_num = re.match(r"^(\s*)(\d+\.)\s+(.+)$", line)
        if m_num:
            indent_level = len(m_num.group(1)) // 2
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.35 + indent_level * 0.25)
            p.paragraph_format.first_line_indent = Inches(-0.2)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            p.paragraph_format.space_after = Pt(4)
            add_inline_runs(p, f"{m_num.group(2)} {m_num.group(3).strip()}", size_pt=12.0)
            i += 1
            continue

        # Normal paragraph (or APA Reference entry)
        para_lines = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt == "---"
                or nxt.startswith("#")
                or nxt.startswith("```")
                or nxt.startswith("|")
                or nxt.startswith(">")
                or re.match(r"^[-*]\s+", nxt)
                or re.match(r"^\d+\.\s+", nxt)
            ):
                break
            para_lines.append(nxt)
            i += 1

        p = doc.add_paragraph()
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        p.paragraph_format.space_after = Pt(6)
        if is_references:
            p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.first_line_indent = Inches(-0.5)
        add_inline_runs(p, " ".join(para_lines), size_pt=12.0)


def build_outputs() -> None:
    """Compile unified Markdown and DOCX deliverables into dist/."""
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    md_parts: list[str] = []
    doc = Document()
    configure_document(doc)

    for key, path, page_break in INPUT_FILES:
        text = path.read_text(encoding="utf-8").strip()
        if key == "chapter3":
            stub_banner = (
                "> **[Alignment Stub — Chapter 3 Methodology Outline]:** "
                "This section captures locked Meeting 1 agreements and methodological alignment; "
                "full prose will be drafted in the next phase.\n"
            )
            lines = text.splitlines()
            if lines and lines[0].startswith("# "):
                text = "\n".join([lines[0], "", stub_banner] + lines[1:])
            else:
                text = f"{stub_banner}\n{text}"

        md_parts.append(text)
        if page_break:
            doc.add_page_break()
        render_markdown_section(doc, text, is_references=(key == "references"))

    unified_md = "\n\n---\n\n".join(md_parts) + "\n"
    OUT_MD.write_text(unified_md, encoding="utf-8")
    doc.save(OUT_DOCX)
    print(f"Wrote {OUT_MD} ({OUT_MD.stat().st_size} bytes)")
    print(f"Wrote {OUT_DOCX} ({OUT_DOCX.stat().st_size} bytes)")


if __name__ == "__main__":
    build_outputs()
