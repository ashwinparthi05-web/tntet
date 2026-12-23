"""
Phase 1: Automated Source Acquisition for TNTET Paper 2 (Maths & Science)
Attempts to fetch public TNTET Paper 2 past papers, Samacheer Kalvi indices,
and TRB CDP syllabus metadata. Uses resilient fallback caching so a blocked
or offline URL never halts the pipeline.
"""

import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

from syllabus import (
    PAST_PAPER_SHIFTS,
    CDP_UNITS,
    SCIENCE_CHAPTERS,
    MATHS_CHAPTERS,
    TAMIL_CHAPTERS,
    ENGLISH_CHAPTERS,
)

SOURCES_DIR = Path(__file__).resolve().parent / "sources"

PUBLIC_TARGETS = [
    {
        "name": "trb_tn_official",
        "category": "syllabus",
        "url": "https://trb.tn.gov.in/",
    },
    {
        "name": "tntextbooks_samacheer",
        "category": "textbooks",
        "url": "https://www.tntextbooks.in/p/school-books.html",
    },
    {
        "name": "tamilaruvi_tntet",
        "category": "past_papers",
        "url": "https://www.tamilaruvi.in/p/tntet-previous-year-question-papers.html",
    },
    {
        "name": "prepp_tntet_paper2",
        "category": "past_papers",
        "url": "https://prepp.in/tntet-exam/practice-papers",
    },
    {
        "name": "testbook_tntet",
        "category": "past_papers",
        "url": "https://testbook.com/tntet/previous-year-papers",
    },
]


def try_fetch_url(url: str, timeout: int = 6) -> dict:
    """Attempt an HTTP GET with a short timeout; return status & snippet."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; TNTET-StudyPipeline/1.0)"
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(65536)
            text = raw.decode("utf-8", errors="replace")
            return {
                "url": url,
                "status": getattr(resp, "status", 200),
                "bytes_read": len(raw),
                "ok": True,
                "snippet": text[:300],
            }
    except Exception as exc:
        return {
            "url": url,
            "status": None,
            "bytes_read": 0,
            "ok": False,
            "error": str(exc),
        }


def try_extract_pdf_text(pdf_path: Path) -> str:
    """
    Resilient PDF text extractor: tries PyMuPDF (fitz) first,
    and falls back to pytesseract OCR (eng+tam) if pages are image-only.
    """
    try:
        import fitz  # PyMuPDF
    except ImportError:
        return ""

    extracted = []
    with fitz.open(pdf_path) as doc:
        for page in doc:
            txt = page.get_text("text").strip()
            if txt:
                extracted.append(txt)
            else:
                try:
                    import pytesseract
                    from PIL import Image
                    import io

                    pix = page.get_pixmap(dpi=200)
                    img = Image.open(io.BytesIO(pix.tobytes("png")))
                    ocr_txt = pytesseract.image_to_string(img, lang="eng+tam")
                    extracted.append(ocr_txt.strip())
                except Exception:
                    pass
    return "\n".join(extracted)


def run_acquisition(skip_network: bool = False) -> Path:
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)
    fetch_results = []

    if not skip_network:
        for target in PUBLIC_TARGETS:
            res = try_fetch_url(target["url"])
            res["name"] = target["name"]
            res["category"] = target["category"]
            fetch_results.append(res)
    else:
        for target in PUBLIC_TARGETS:
            fetch_results.append(
                {
                    "name": target["name"],
                    "category": target["category"],
                    "url": target["url"],
                    "ok": False,
                    "error": "Skipped network probe (offline fallback mode)",
                }
            )

    # Check if any local PDFs were placed in pipeline/sources/pdfs/
    pdf_dir = SOURCES_DIR / "pdfs"
    pdf_dir.mkdir(exist_ok=True)
    local_pdfs = []
    for pdf_file in sorted(pdf_dir.glob("*.pdf")):
        txt = try_extract_pdf_text(pdf_file)
        local_pdfs.append({"file": pdf_file.name, "chars_extracted": len(txt)})

    manifest = {
        "acquired_at": datetime.now(timezone.utc).isoformat(),
        "network_probes": fetch_results,
        "local_pdfs_processed": local_pdfs,
        "fallback_activated": not any(r.get("ok") for r in fetch_results),
        "structured_curriculum_sources": {
            "past_paper_shifts": len(PAST_PAPER_SHIFTS),
            "cdp_units": len(CDP_UNITS),
            "science_chapters": len(SCIENCE_CHAPTERS),
            "maths_chapters": len(MATHS_CHAPTERS),
            "tamil_chapters": len(TAMIL_CHAPTERS),
            "english_chapters": len(ENGLISH_CHAPTERS),
        },
    }

    manifest_path = SOURCES_DIR / "source_manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"[fetch_sources] Wrote manifest -> {manifest_path}")
    print(
        f"[fetch_sources] Live HTTP hits: {sum(1 for r in fetch_results if r.get('ok'))}/{len(fetch_results)} "
        f"| Fallback curriculum active: {manifest['fallback_activated']}"
    )
    return manifest_path


if __name__ == "__main__":
    skip = "--offline" in sys.argv
    run_acquisition(skip_network=skip)
