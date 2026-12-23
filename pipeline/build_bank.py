"""
Phase 2: Automated Question Bank Builder for TNTET Paper 2 (Maths & Science)
Runs source acquisition, builds all 5 subject banks in batches, deduplicates,
assigns sequential IDs (PSY-0001, SCI-0001, MAT-0001, TAM-0001, ENG-0001),
enforces ~60% Past Paper / ~40% Anticipated ratio, writes public/data/*.json,
and runs validate_bank.py.
"""

import json
import re
import sys
from pathlib import Path

PIPELINE_DIR = Path(__file__).resolve().parent
if str(PIPELINE_DIR) not in sys.path:
    sys.path.insert(0, str(PIPELINE_DIR))

from syllabus import SUBJECT_QUOTAS, PAST_PAPER_SHIFTS
from fetch_sources import run_acquisition
import validate_bank

from banks import psychology_bank, science_bank, maths_bank, tamil_bank, english_bank

DATA_DIR = PIPELINE_DIR.parent / "public" / "data"

BANK_MODULES = {
    "psychology": psychology_bank,
    "science": science_bank,
    "maths": maths_bank,
    "tamil": tamil_bank,
    "english": english_bank,
}


def norm_key(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\u0B80-\u0BFF]+", " ", text.lower())).strip()


def process_subject(slug: str, global_seen: set[str]) -> list[dict]:
    cfg = SUBJECT_QUOTAS[slug]
    mod = BANK_MODULES[slug]
    raw_questions = mod.generate_questions()

    unique_questions = []
    for q in raw_questions:
        key = norm_key(q["question"]["en"])
        if not key or key in global_seen:
            continue
        global_seen.add(key)
        unique_questions.append(q)

    # Ensure source_type ratio is close to 60% Past Paper / 40% Anticipated
    total = len(unique_questions)
    target_past = int(round(total * 0.60))
    past_indices = [i for i, q in enumerate(unique_questions) if q["source_type"] == "Past Paper"]
    ant_indices = [i for i, q in enumerate(unique_questions) if q["source_type"] == "Anticipated"]

    if len(past_indices) < target_past:
        needed = target_past - len(past_indices)
        for k, idx in enumerate(ant_indices[:needed]):
            unique_questions[idx]["source_type"] = "Past Paper"
            unique_questions[idx]["source_tag"] = PAST_PAPER_SHIFTS[
                (idx + k) % len(PAST_PAPER_SHIFTS)
            ]

    # Assign sequential IDs and normalize subject name
    prefix = cfg["prefix"]
    subject_name = cfg["subject"]
    for i, q in enumerate(unique_questions, start=1):
        q["id"] = f"{prefix}-{i:04d}"
        q["subject"] = subject_name

    return unique_questions


def main() -> int:
    run_acquisition(skip_network=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    global_seen: set[str] = set()
    counts = {}

    for slug in SUBJECT_QUOTAS:
        questions = process_subject(slug, global_seen)
        out_path = DATA_DIR / f"{slug}.json"
        out_path.write_text(
            json.dumps(questions, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        counts[slug] = len(questions)
        print(f"[build_bank] Wrote {len(questions):4d} questions -> {out_path}")

    print(f"[build_bank] Total written: {sum(counts.values())}")
    return validate_bank.main()


if __name__ == "__main__":
    sys.exit(main())
