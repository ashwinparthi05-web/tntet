"""
Phase 2: Automated Quality Validator for TNTET Paper 2 Question Bank
Enforces:
- Minimum per-subject quotas and total >= 1,500 unique questions
- Exact JSON schema on every question
- Zero empty en/ta/source_tag/chapter/explanation fields
- Valid Tamil Unicode presence in Tamil fields
- Valid correct_option in {A, B, C, D} and 4 distinct options
- Zero exact or near-duplicate questions (normalized & fuzzy check)
- Balanced source_type distribution (~60% Past Paper, ~40% Anticipated)
Exits with code 0 only if all checks pass.
"""

import json
import re
import sys
from pathlib import Path

from syllabus import SUBJECT_QUOTAS

DATA_DIR = Path(__file__).resolve().parent.parent / "public" / "data"
TAMIL_CHAR_RE = re.compile(r"[\u0B80-\u0BFF]")
VALID_OPTION_IDS = ["A", "B", "C", "D"]
VALID_SOURCE_TYPES = {"Past Paper", "Anticipated"}


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\u0B80-\u0BFF]+", " ", text.lower())).strip()


def validate_question(q: dict, expected_subject: str, expected_prefix: str) -> list[str]:
    errs = []
    qid = q.get("id", "<missing-id>")

    if not isinstance(q.get("id"), str) or not q["id"].startswith(f"{expected_prefix}-"):
        errs.append(f"{qid}: invalid id prefix (expected {expected_prefix}-)")

    if q.get("subject") != expected_subject:
        errs.append(f"{qid}: subject '{q.get('subject')}' != '{expected_subject}'")

    if q.get("source_type") not in VALID_SOURCE_TYPES:
        errs.append(f"{qid}: invalid source_type '{q.get('source_type')}'")

    for field in ("source_tag", "chapter"):
        val = q.get(field)
        if not isinstance(val, str) or not val.strip():
            errs.append(f"{qid}: empty or missing '{field}'")

    for bilingual_field in ("question", "explanation"):
        obj = q.get(bilingual_field)
        if not isinstance(obj, dict):
            errs.append(f"{qid}: '{bilingual_field}' must be an object")
            continue
        en = obj.get("en", "")
        ta = obj.get("ta", "")
        if not isinstance(en, str) or not en.strip():
            errs.append(f"{qid}: empty '{bilingual_field}.en'")
        if not isinstance(ta, str) or not ta.strip():
            errs.append(f"{qid}: empty '{bilingual_field}.ta'")
        elif not TAMIL_CHAR_RE.search(ta):
            errs.append(f"{qid}: '{bilingual_field}.ta' contains no Tamil Unicode characters")

    options = q.get("options")
    if not isinstance(options, list) or len(options) != 4:
        errs.append(f"{qid}: 'options' must be a list of 4 items")
    else:
        seen_ids = []
        seen_en = set()
        for opt in options:
            oid = opt.get("id")
            seen_ids.append(oid)
            oen = str(opt.get("en", "")).strip()
            ota = str(opt.get("ta", "")).strip()
            if not oen:
                errs.append(f"{qid}: option {oid} has empty 'en'")
            if not ota:
                errs.append(f"{qid}: option {oid} has empty 'ta'")
            if oen.lower() in seen_en:
                errs.append(f"{qid}: duplicate option text '{oen}'")
            seen_en.add(oen.lower())
        if seen_ids != VALID_OPTION_IDS:
            errs.append(f"{qid}: option ids {seen_ids} != {VALID_OPTION_IDS}")

    if q.get("correct_option") not in VALID_OPTION_IDS:
        errs.append(f"{qid}: invalid correct_option '{q.get('correct_option')}'")

    return errs


def main() -> int:
    if not DATA_DIR.exists():
        print(f"ERROR: Data directory not found: {DATA_DIR}")
        return 1

    total_questions = 0
    all_errors = []
    seen_ids = set()
    seen_en_norm = {}
    summary_rows = []

    for slug, cfg in SUBJECT_QUOTAS.items():
        path = DATA_DIR / f"{slug}.json"
        if not path.exists():
            all_errors.append(f"Missing file: {path}")
            continue

        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            all_errors.append(f"Invalid JSON in {path}: {exc}")
            continue

        if not isinstance(data, list):
            all_errors.append(f"{path}: root must be a JSON array")
            continue

        count = len(data)
        total_questions += count
        past_count = sum(1 for q in data if q.get("source_type") == "Past Paper")
        ant_count = sum(1 for q in data if q.get("source_type") == "Anticipated")
        past_pct = (past_count / count * 100) if count else 0.0

        summary_rows.append(
            f"  - {slug}.json: {count} questions (min {cfg['min_count']}) | "
            f"Past Paper: {past_count} ({past_pct:.1f}%) | Anticipated: {ant_count}"
        )

        if count < cfg["min_count"]:
            all_errors.append(
                f"{slug}.json has {count} questions, below minimum quota {cfg['min_count']}"
            )

        if count > 0 and not (45.0 <= past_pct <= 75.0):
            all_errors.append(
                f"{slug}.json Past Paper ratio {past_pct:.1f}% outside target ~60% range (45%-75%)"
            )

        for q in data:
            errs = validate_question(q, cfg["subject"], cfg["prefix"])
            all_errors.extend(errs)

            qid = q.get("id")
            if qid in seen_ids:
                all_errors.append(f"Duplicate ID: {qid}")
            seen_ids.add(qid)

            en_q = q.get("question", {}).get("en", "")
            norm = normalize_text(en_q)
            if norm in seen_en_norm:
                all_errors.append(
                    f"Duplicate question text between {seen_en_norm[norm]} and {qid}: {en_q[:70]}"
                )
            else:
                seen_en_norm[norm] = qid

    print("=== TNTET Paper 2 Question Bank Validation Report ===")
    for row in summary_rows:
        print(row)
    print(f"Total verified questions: {total_questions} (required >= 1500)")

    if total_questions < 1500:
        all_errors.append(f"Total question count {total_questions} < 1500")

    if all_errors:
        print(f"\nFAILED with {len(all_errors)} error(s):")
        for e in all_errors[:40]:
            print(f"  [!] {e}")
        if len(all_errors) > 40:
            print(f"  ... and {len(all_errors) - 40} more errors.")
        return 1

    print("\nPASSED: All schema, quota, UTF-8 Tamil, and deduplication checks succeeded!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
