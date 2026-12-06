#!/usr/bin/env python3
"""Compile the HCMUE K49 SPNC Proposal (Title + Chapter 1 + Chapter 2 + References)
into root-level main.md and APA 7th formatted main.docx.

Strict scope: ONLY Title Block, Chapter 1 (Introduction), Chapter 2 (Literature Review),
and References (APA 7th). No Abstract, frontmatter stubs, Methodology, Expected Outcomes,
Timeline, or Appendices.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

REPO_ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT_DIR = REPO_ROOT / "manuscript"

PROPOSAL_TITLE = (
    "An Investigation into Anxiety-Provoking Factors in Consecutive Interpreting "
    "among HCMUE Third-Year English Language Interpreting Students"
)

INPUT_FILES = [
    ("chapter1", MANUSCRIPT_DIR / "01-introduction.md", False),
    ("chapter2", MANUSCRIPT_DIR / "02-literature-review.md", True),
    ("references", MANUSCRIPT_DIR / "06-references.md", True),
]

OUT_MD = REPO_ROOT / "main.md"
OUT_DOCX = REPO_ROOT / "main.docx"

INLINE_TOKEN_RE = re.compile(
    r"(\*\*\*[^*\n]+\*\*\*|\*\*[^*\n]+\*\*|\*[^*\n]+\*|`[^`\n]+`|\[[^\]]+\]\([^)]+\))"
)

CAPTION_LABEL_RE = re.compile(r"^\*\*(Table|Figure)\s+\d+(?:\.\d+)?\*\*$")


def set_run_fonts(run, font_name: str = "Times New Roman") -> None:
    """Ensure consistent font family across ASCII, high-ANSI, and complex script XML nodes."""
    run.font.name = font_name
    r_pr = run._r.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    r_fonts.set(qn("w:ascii"), font_name)
    r_fonts.set(qn("w:hAnsi"), font_name)
    r_fonts.set(qn("w:cs"), font_name)


def style_run(
    run,
    font_name: str = "Times New Roman",
    size_pt: float = 12.0,
    bold: bool | None = None,
    italic: bool | None = None,
    color: RGBColor = RGBColor(0, 0, 0),
) -> None:
    """Apply consistent APA typography styling to a docx Run."""
    set_run_fonts(run, font_name)
    run.font.size = Pt(size_pt)
    run.font.color.rgb = color
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def add_inline_runs(
    paragraph,
    text: str,
    font_name: str = "Times New Roman",
    size_pt: float = 12.0,
    base_bold: bool = False,
    base_italic: bool = False,
    color: RGBColor = RGBColor(0, 0, 0),
) -> None:
    """Parse Markdown inline formatting (***bold-italic***, **bold**, *italic*, `code`, links)."""
    pos = 0
    for match in INLINE_TOKEN_RE.finditer(text):
        if match.start() > pos:
            r = paragraph.add_run(text[pos : match.start()])
            style_run(r, font_name, size_pt, bold=base_bold, italic=base_italic, color=color)
        token = match.group(0)
        if token.startswith("***") and token.endswith("***"):
            r = paragraph.add_run(token[3:-3])
            style_run(r, font_name, size_pt, bold=True, italic=True, color=color)
        elif token.startswith("**") and token.endswith("**"):
            r = paragraph.add_run(token[2:-2])
            style_run(r, font_name, size_pt, bold=True, italic=base_italic, color=color)
        elif token.startswith("*") and token.endswith("*"):
            r = paragraph.add_run(token[1:-1])
            style_run(r, font_name, size_pt, bold=base_bold, italic=True, color=color)
        elif token.startswith("`") and token.endswith("`"):
            r = paragraph.add_run(token[1:-1])
            style_run(
                r,
                "Courier New",
                max(size_pt - 1.0, 9.5),
                bold=base_bold,
                italic=base_italic,
                color=color,
            )
        elif token.startswith("["):
            m_link = re.match(r"\[([^\]]+)\]\(([^)]+)\)", token)
            label = m_link.group(1) if m_link else token
            r = paragraph.add_run(label)
            style_run(r, font_name, size_pt, bold=base_bold, italic=base_italic, color=color)
        pos = match.end()
    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        style_run(r, font_name, size_pt, bold=base_bold, italic=base_italic, color=color)


def set_cell_shading(cell, fill_hex: str) -> None:
    """Apply solid background shading to a Word table cell."""
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    tc_pr.append(shd)


def set_cell_margins(
    cell, top: int = 75, bottom: int = 75, left: int = 100, right: int = 100
) -> None:
    """Set table cell margins in dxa (twips)."""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tc_mar.append(node)
    tc_pr.append(tc_mar)


def set_table_borders(
    table,
    *,
    top: tuple[str, str, str] = ("single", "8", "222222"),
    bottom: tuple[str, str, str] = ("single", "8", "222222"),
    left: tuple[str, str, str] = ("none", "0", "auto"),
    right: tuple[str, str, str] = ("none", "0", "auto"),
    inside_h: tuple[str, str, str] = ("single", "4", "CCCCCC"),
    inside_v: tuple[str, str, str] = ("none", "0", "auto"),
) -> None:
    """Apply clean APA 7th horizontal-rule table borders via OpenXML."""
    tbl_pr = table._tbl.tblPr
    existing = tbl_pr.find(qn("w:tblBorders"))
    if existing is not None:
        tbl_pr.remove(existing)
    borders = OxmlElement("w:tblBorders")
    mapping = {
        "top": top,
        "bottom": bottom,
        "left": left,
        "right": right,
        "insideH": inside_h,
        "insideV": inside_v,
    }
    for edge, (val, sz, color) in mapping.items():
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), val)
        el.set(qn("w:sz"), sz)
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    tbl_pr.append(borders)


def set_cell_bottom_border(cell, sz: str = "6", color: str = "222222") -> None:
    """Apply a crisp bottom rule beneath header cells (APA 7th table convention)."""
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_borders = tc_pr.find(qn("w:tcBorders"))
    if tc_borders is None:
        tc_borders = OxmlElement("w:tcBorders")
        tc_pr.append(tc_borders)
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), sz)
    bottom.set(qn("w:space"), "0")
    bottom.set(qn("w:color"), color)
    tc_borders.append(bottom)


def set_row_repeat_header(row) -> None:
    """Mark a Word table row as a repeating header across page breaks."""
    tr_pr = row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:tblHeader"))


def set_row_cant_split(row) -> None:
    """Prevent a table row from splitting across a page break."""
    tr_pr = row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:cantSplit"))


def set_paragraph_bottom_border(paragraph, color: str = "444444", sz: str = "6") -> None:
    """Add a subtle horizontal divider beneath a title block."""
    p_pr = paragraph._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), sz)
    bottom.set(qn("w:space"), "8")
    bottom.set(qn("w:color"), color)
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_page_number_header(section) -> None:
    """Add APA 7th top-right page number in Times New Roman 12pt."""
    header = section.header
    p = header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)

    r_begin = p.add_run()
    style_run(r_begin, size_pt=12.0)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    r_begin._r.append(fld_begin)

    r_instr = p.add_run()
    style_run(r_instr, size_pt=12.0)
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    r_instr._r.append(instr)

    r_sep = p.add_run()
    style_run(r_sep, size_pt=12.0)
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    r_sep._r.append(fld_sep)

    r_end = p.add_run()
    style_run(r_end, size_pt=12.0)
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    r_end._r.append(fld_end)


def configure_document(doc: Document) -> None:
    """Configure US Letter margins, page numbers, and default APA Normal style."""
    for section in doc.sections:
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        add_page_number_header(section)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    r_pr = normal.element.get_or_add_rPr()
    r_fonts = r_pr.find(qn("w:rFonts"))
    if r_fonts is None:
        r_fonts = OxmlElement("w:rFonts")
        r_pr.insert(0, r_fonts)
    r_fonts.set(qn("w:ascii"), "Times New Roman")
    r_fonts.set(qn("w:hAnsi"), "Times New Roman")
    r_fonts.set(qn("w:cs"), "Times New Roman")

    pf = normal.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_before = Pt(0)
    pf.space_after = Pt(6)


def add_title_block(doc: Document, title: str) -> None:
    """Render the proposal title block cleanly at the top of Page 1."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_before = Pt(4)
    pf.space_after = Pt(14)
    pf.keep_with_next = True
    r = p.add_run(title)
    style_run(r, "Times New Roman", size_pt=14.0, bold=True)
    set_paragraph_bottom_border(p, color="555555", sz="6")


def add_apa_heading(doc: Document, level: int, text: str) -> None:
    """Add an APA 7th formatted heading (Times New Roman 12pt across all levels)."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.keep_with_next = True
    if level == 1:
        # APA 7th Level 1: Centered, Bold, Title Case
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf.space_before = Pt(12)
        pf.space_after = Pt(10)
        add_inline_runs(p, text, size_pt=12.0, base_bold=True)
    elif level == 2:
        # APA 7th Level 2: Flush Left, Bold, Title Case
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(10)
        pf.space_after = Pt(6)
        add_inline_runs(p, text, size_pt=12.0, base_bold=True)
    elif level == 3:
        # APA 7th Level 3: Flush Left, Bold Italic, Title Case
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(8)
        pf.space_after = Pt(4)
        add_inline_runs(p, text, size_pt=12.0, base_bold=True, base_italic=True)
    else:
        # APA 7th Level 4: Indented, Bold
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.left_indent = Inches(0.5)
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


def add_markdown_table(doc: Document, table_lines: list[str], followed_by_note: bool = False) -> None:
    """Convert Markdown table lines into an APA 7th formatted Word table."""
    parsed_rows = [parse_table_row(line) for line in table_lines]
    rows = [r for r in parsed_rows if not is_separator_row(r)]
    if not rows:
        return
    num_cols = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table)

    # Full printable width = 6.5 inches (8.5 - 2*1.0)
    if num_cols == 5:
        col_widths = [Inches(1.15), Inches(1.00), Inches(1.15), Inches(1.75), Inches(1.45)]
    else:
        col_widths = [Inches(6.5 / num_cols)] * num_cols

    for r_idx, row_data in enumerate(rows):
        row = table.rows[r_idx]
        set_row_cant_split(row)
        if r_idx == 0:
            set_row_repeat_header(row)
        for c_idx in range(num_cols):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.text = ""
            set_cell_margins(cell, top=65, bottom=65, left=85, right=85)
            if r_idx == 0:
                set_cell_shading(cell, "F2F2F2")
                set_cell_bottom_border(cell, sz="6", color="222222")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            text = row_data[c_idx] if c_idx < len(row_data) else ""
            add_inline_runs(p, text, size_pt=10.0, base_bold=(r_idx == 0))

    if not followed_by_note:
        spacer = doc.add_paragraph()
        spacer.paragraph_format.space_before = Pt(0)
        spacer.paragraph_format.space_after = Pt(6)


def parse_mermaid_flowchart(code_lines: list[str]) -> dict | None:
    """Parse a Mermaid flowchart with subgraphs, labeled nodes, and directed edges."""
    subgraphs: list[dict] = []
    current_sg: dict | None = None
    standalone_nodes: list[tuple[str, str]] = []
    nodes_by_id: dict[str, str] = {}
    edges: list[tuple[str, str]] = []

    sg_re = re.compile(r'^subgraph\s+\w+\["([^"]+)"\]$')
    node_re = re.compile(r'^(\w+)\["([^"]+)"\]$')
    edge_re = re.compile(r"^(\w+)\s*-->\s*(\w+)$")

    for raw in code_lines:
        s = raw.strip()
        if not s or s.startswith("flowchart ") or s.startswith("graph "):
            continue
        m_sg = sg_re.match(s)
        if m_sg:
            current_sg = {"title": m_sg.group(1), "nodes": []}
            subgraphs.append(current_sg)
            continue
        if s == "end":
            current_sg = None
            continue
        m_node = node_re.match(s)
        if m_node:
            nid, raw_label = m_node.group(1), m_node.group(2)
            parts = [p.strip() for p in re.split(r"<br\s*/?>", raw_label) if p.strip()]
            clean_label = " ".join(parts)
            nodes_by_id[nid] = clean_label
            if current_sg is not None:
                current_sg["nodes"].append((nid, parts))
            else:
                standalone_nodes.append((nid, parts))
            continue
        m_edge = edge_re.match(s)
        if m_edge:
            edges.append((m_edge.group(1), m_edge.group(2)))

    if not subgraphs and not standalone_nodes:
        return None
    return {
        "subgraphs": subgraphs,
        "standalone": standalone_nodes,
        "nodes_by_id": nodes_by_id,
        "edges": edges,
    }


def short_node_name(nid: str, nodes_by_id: dict[str, str], subgraphs: list[dict]) -> str:
    """Extract the concise lead label (first line) of a parsed Mermaid node."""
    for sg in subgraphs:
        for node_id, parts in sg["nodes"]:
            if node_id == nid:
                # Strip leading "1. " numbering for pathway summaries
                return re.sub(r"^\d+\.\s*", "", parts[0])
    return nodes_by_id.get(nid, nid)


def add_schematic_box(doc: Document, lang: str, code_lines: list[str]) -> None:
    """Render a Mermaid diagram as a clean APA-styled schematic callout box."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(
        table,
        top=("single", "6", "B8C4D4"),
        bottom=("single", "6", "B8C4D4"),
        left=("single", "18", "2F4F7F"),
        right=("single", "6", "B8C4D4"),
        inside_h=("none", "0", "auto"),
        inside_v=("none", "0", "auto"),
    )

    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    cell.text = ""
    set_cell_shading(cell, "F6F8FB")
    set_cell_margins(cell, top=120, bottom=120, left=180, right=160)

    parsed = parse_mermaid_flowchart(code_lines) if lang.lower() == "mermaid" else None

    if parsed:
        subgraphs = parsed["subgraphs"]
        standalone = parsed["standalone"]
        nodes_by_id = parsed["nodes_by_id"]
        edges = parsed["edges"]

        # Map incoming edges per target node
        incoming: dict[str, list[str]] = {}
        for src, dst in edges:
            incoming.setdefault(dst, []).append(src)

        first_para = True

        def next_p(space_before: float = 0.0, space_after: float = 3.0, align=WD_ALIGN_PARAGRAPH.LEFT):
            nonlocal first_para
            p = cell.paragraphs[0] if first_para else cell.add_paragraph()
            first_para = False
            p.alignment = align
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p.paragraph_format.space_before = Pt(space_before)
            p.paragraph_format.space_after = Pt(space_after)
            return p

        # Header label inside callout
        hdr = next_p(space_before=0, space_after=6)
        r_hdr = hdr.add_run("Conceptual Framework Schematic")
        style_run(r_hdr, size_pt=11.0, bold=True, color=RGBColor(0x1F, 0x3A, 0x60))

        for sg_idx, sg in enumerate(subgraphs):
            if sg_idx > 0:
                arrow_p = next_p(space_before=4, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
                r_arr = arrow_p.add_run("↓   activates / feeds into   ↓")
                style_run(r_arr, size_pt=10.0, italic=True, color=RGBColor(0x3B, 0x55, 0x7A))

            sg_p = next_p(space_before=2, space_after=3)
            r_sg = sg_p.add_run(f"Stage {sg_idx + 1}: {sg['title']}")
            style_run(r_sg, size_pt=10.5, bold=True)

            for nid, parts in sg["nodes"]:
                np = next_p(space_before=1, space_after=2)
                np.paragraph_format.left_indent = Inches(0.22)
                title_part = parts[0]
                detail_part = " ".join(parts[1:]) if len(parts) > 1 else ""
                r_bullet = np.add_run("•  ")
                style_run(r_bullet, size_pt=10.0, bold=True, color=RGBColor(0x2F, 0x4F, 0x7F))
                r_title = np.add_run(title_part)
                style_run(r_title, size_pt=10.0, bold=True)
                if detail_part:
                    sep = " " if detail_part.startswith("(") else " — "
                    r_det = np.add_run(f"{sep}{detail_part}")
                    style_run(r_det, size_pt=10.0)

                # For downstream mechanism stages, show incoming drivers explicitly
                if sg_idx > 0 and nid in incoming:
                    drivers = [short_node_name(s, nodes_by_id, subgraphs) for s in incoming[nid]]
                    r_drv = np.add_run(f"  [Driven by: {', '.join(drivers)}]")
                    style_run(r_drv, size_pt=9.5, italic=True, color=RGBColor(0x33, 0x33, 0x33))

        if standalone:
            arrow_p = next_p(space_before=5, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
            r_arr = arrow_p.add_run("↓   culminates in   ↓")
            style_run(r_arr, size_pt=10.0, italic=True, color=RGBColor(0x3B, 0x55, 0x7A))

            for nid, parts in standalone:
                out_p = next_p(space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
                out_text = " ".join(parts)
                r_lbl = out_p.add_run("Outcome: ")
                style_run(r_lbl, size_pt=10.5, bold=True, color=RGBColor(0x1F, 0x3A, 0x60))
                r_out = out_p.add_run(out_text)
                style_run(r_out, size_pt=10.5, bold=True)
                if nid in incoming:
                    drivers = [short_node_name(s, nodes_by_id, subgraphs) for s in incoming[nid]]
                    drv_p = next_p(space_before=1, space_after=0, align=WD_ALIGN_PARAGRAPH.CENTER)
                    r_drv = drv_p.add_run(f"(Pathways from: {', '.join(drivers)})")
                    style_run(r_drv, size_pt=9.5, italic=True, color=RGBColor(0x33, 0x33, 0x33))
    else:
        title_p = cell.paragraphs[0]
        title_p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
        title_p.paragraph_format.space_after = Pt(4)
        r_title = title_p.add_run(f"Schematic Block ({lang or 'text'})")
        style_run(r_title, size_pt=11.0, bold=True, italic=True)
        for line in code_lines:
            p = cell.add_paragraph()
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(1)
            r = p.add_run(line)
            style_run(r, "Courier New", 9.0)

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(6)


def next_nonempty_line(lines: list[str], start_idx: int) -> str:
    """Return the next non-empty stripped line starting at start_idx, or empty string."""
    j = start_idx
    while j < len(lines):
        s = lines[j].strip()
        if s:
            return s
        j += 1
    return ""


def render_markdown_section(doc: Document, md_text: str, is_references: bool = False) -> None:
    """Render a Markdown chapter or References section into APA-formatted python-docx blocks."""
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
            nxt = next_nonempty_line(lines, i)
            followed_by_note = nxt.startswith("*Note.*")
            add_markdown_table(doc, table_lines, followed_by_note=followed_by_note)
            continue

        # Headings
        m_head = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if m_head:
            level = len(m_head.group(1))
            add_apa_heading(doc, level, m_head.group(2).strip())
            i += 1
            continue

        # APA 7th Table / Figure label + italic title pair (**Table 2.1**\n*Title*)
        if CAPTION_LABEL_RE.match(stripped):
            p_lbl = doc.add_paragraph()
            p_lbl.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            p_lbl.paragraph_format.space_before = Pt(10)
            p_lbl.paragraph_format.space_after = Pt(2)
            p_lbl.paragraph_format.keep_with_next = True
            add_inline_runs(p_lbl, stripped, size_pt=12.0)
            i += 1
            if i < len(lines) and lines[i].strip().startswith("*") and lines[i].strip().endswith("*"):
                p_title = doc.add_paragraph()
                p_title.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
                p_title.paragraph_format.space_before = Pt(0)
                p_title.paragraph_format.space_after = Pt(4)
                p_title.paragraph_format.keep_with_next = True
                add_inline_runs(p_title, lines[i].strip(), size_pt=12.0)
                i += 1
            continue

        # APA 7th Table Note (*Note.* ...)
        if stripped.startswith("*Note.*"):
            note_lines = [stripped]
            i += 1
            while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith(("#", "|", "---", "```")):
                note_lines.append(lines[i].strip())
                i += 1
            p_note = doc.add_paragraph()
            p_note.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p_note.paragraph_format.space_before = Pt(4)
            p_note.paragraph_format.space_after = Pt(10)
            add_inline_runs(p_note, " ".join(note_lines), size_pt=10.5)
            continue

        # Blockquote
        if stripped.startswith(">"):
            quote_parts = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_parts.append(lines[i].strip().lstrip(">").strip())
                i += 1
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.5)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            p.paragraph_format.space_after = Pt(6)
            add_inline_runs(p, " ".join(quote_parts), size_pt=12.0)
            continue

        # Bulleted list
        m_bullet = re.match(r"^(\s*)[-*]\s+(.+)$", line)
        if m_bullet:
            indent_level = len(m_bullet.group(1)) // 2
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.4 + indent_level * 0.25)
            p.paragraph_format.first_line_indent = Inches(-0.18)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            p.paragraph_format.space_after = Pt(4)
            add_inline_runs(p, f"•  {m_bullet.group(2).strip()}", size_pt=12.0)
            i += 1
            continue

        # Numbered list
        m_num = re.match(r"^(\s*)(\d+\.)\s+(.+)$", line)
        if m_num:
            indent_level = len(m_num.group(1)) // 2
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.4 + indent_level * 0.25)
            p.paragraph_format.first_line_indent = Inches(-0.22)
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            p.paragraph_format.space_after = Pt(4)
            add_inline_runs(p, f"{m_num.group(2)} {m_num.group(3).strip()}", size_pt=12.0)
            i += 1
            continue

        # Normal paragraph (or APA 7th Reference entry with 0.5-inch hanging indent)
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
                or nxt.startswith("*Note.*")
                or CAPTION_LABEL_RE.match(nxt)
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
    """Compile strictly scoped root-level main.md and main.docx."""
    md_parts: list[str] = [f"# {PROPOSAL_TITLE}"]
    doc = Document()
    configure_document(doc)
    add_title_block(doc, PROPOSAL_TITLE)

    for key, path, page_break in INPUT_FILES:
        if not path.exists():
            raise FileNotFoundError(f"Missing required manuscript input: {path}")
        text = path.read_text(encoding="utf-8").strip()
        md_parts.append(text)
        if page_break:
            doc.add_page_break()
        render_markdown_section(doc, text, is_references=(key == "references"))

    unified_md = "\n\n---\n\n".join(md_parts) + "\n"
    OUT_MD.write_text(unified_md, encoding="utf-8")
    doc.save(OUT_DOCX)
    print(f"Wrote {OUT_MD} ({OUT_MD.stat().st_size:,} bytes)")
    print(f"Wrote {OUT_DOCX} ({OUT_DOCX.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_outputs()
