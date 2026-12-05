#!/usr/bin/env python3
"""Extract text from PDFs in research/papers/ into research/extracted/.

Uses pdftotext first; falls back to pdftoppm + tesseract (vie+eng) if text
density is < 150 chars/page or --ocr is passed. Includes an optional --vietocr
hook note for garbled Vietnamese scans if ever needed.
"""
import argparse
import glob
import os
import shutil
import subprocess
import tempfile


def page_count(pdf_path: str) -> int:
    res = subprocess.run(["pdfinfo", pdf_path], capture_output=True, text=True)
    for line in res.stdout.splitlines():
        if line.startswith("Pages:"):
            try:
                return max(1, int(line.split(":", 1)[1].strip()))
            except ValueError:
                pass
    return 1


def extract_pdftotext(pdf_path: str) -> str:
    res = subprocess.run(["pdftotext", "-layout", pdf_path, "-"], capture_output=True, text=True)
    return res.stdout if res.returncode == 0 else ""


def extract_ocr(pdf_path: str, lang: str = "vie+eng") -> str:
    pages = []
    with tempfile.TemporaryDirectory() as tmpdir:
        subprocess.run(
            ["pdftoppm", "-png", "-r", "200", pdf_path, os.path.join(tmpdir, "page")],
            check=True,
        )
        for img in sorted(glob.glob(os.path.join(tmpdir, "page-*.png"))):
            out = subprocess.run(
                ["tesseract", img, "stdout", "-l", lang],
                capture_output=True,
                text=True,
            )
            pages.append(f"=== {os.path.basename(img)} ===\n{out.stdout.strip()}")
    return "\n\n".join(pages)


def process_file(src_path: str, out_dir: str, force_ocr: bool = False) -> tuple[str, int, str]:
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.basename(src_path)
    stem, ext = os.path.splitext(base)
    out_path = os.path.join(out_dir, f"{stem}.txt")

    if ext.lower() == ".txt":
        shutil.copyfile(src_path, out_path)
        size = os.path.getsize(out_path)
        return base, size, "copied-txt"

    pages = page_count(src_path)
    text = "" if force_ocr else extract_pdftotext(src_path)
    mode = "pdftotext"
    if force_ocr or (len(text.strip()) / pages) < 150:
        text = extract_ocr(src_path)
        mode = "tesseract-ocr"

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    return base, len(text), mode


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract text from research/papers/* to research/extracted/*")
    parser.add_argument("--papers-dir", default=os.path.join(os.path.dirname(__file__), "..", "research", "papers"))
    parser.add_argument("--out-dir", default=os.path.join(os.path.dirname(__file__), "..", "research", "extracted"))
    parser.add_argument("--ocr", action="store_true", help="Force OCR even if PDF has a text layer")
    parser.add_argument("--file", help="Process only a single file path")
    args = parser.parse_args()

    out_dir = os.path.abspath(args.out_dir)
    if args.file:
        files = [os.path.abspath(args.file)]
    else:
        papers_dir = os.path.abspath(args.papers_dir)
        files = sorted(
            os.path.join(papers_dir, fn)
            for fn in os.listdir(papers_dir)
            if fn.lower().endswith((".pdf", ".txt"))
        )

    for fp in files:
        name, nchars, mode = process_file(fp, out_dir, force_ocr=args.ocr)
        print(f"{name}: {nchars} chars [{mode}]")


if __name__ == "__main__":
    main()
