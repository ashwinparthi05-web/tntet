"""Shared utilities for constructing schema-compliant bilingual TNTET MCQs."""

import hashlib
from syllabus import PAST_PAPER_SHIFTS

LETTERS = ["A", "B", "C", "D"]


def make_mcq(
    subject: str,
    chapter: str,
    anticipated_tag: str,
    q_en: str,
    q_ta: str,
    correct_en: str,
    correct_ta: str,
    distractors: list[tuple[str, str]],
    exp_en: str,
    exp_ta: str,
    force_source_type: str | None = None,
    past_paper_tag: str | None = None,
) -> dict:
    """
    Build a schema-compliant question dict (id is assigned by build_bank.py).
    Deterministically permutes the 4 options based on question text hash so
    correct answers are evenly distributed across A, B, C, D.
    """
    assert len(distractors) == 3, f"Need exactly 3 distractors, got {len(distractors)}"
    h = int(hashlib.md5(q_en.encode("utf-8")).hexdigest(), 16)

    # Deterministic permutation of 4 options
    items = [(correct_en, correct_ta, True)] + [
        (d_en, d_ta, False) for d_en, d_ta in distractors
    ]
    # Rotate and swap deterministically using hash
    order = [0, 1, 2, 3]
    for i in range(3, 0, -1):
        j = (h >> (i * 4)) % (i + 1)
        order[i], order[j] = order[j], order[i]

    options = []
    correct_letter = "A"
    for idx, orig_idx in enumerate(order):
        en_txt, ta_txt, is_correct = items[orig_idx]
        letter = LETTERS[idx]
        options.append({"id": letter, "en": str(en_txt).strip(), "ta": str(ta_txt).strip()})
        if is_correct:
            correct_letter = letter

    # Determine source_type & source_tag (~60% Past Paper, ~40% Anticipated)
    if force_source_type in ("Past Paper", "Anticipated"):
        source_type = force_source_type
    else:
        source_type = "Past Paper" if (h % 10) < 6 else "Anticipated"

    if source_type == "Past Paper":
        source_tag = past_paper_tag or PAST_PAPER_SHIFTS[h % len(PAST_PAPER_SHIFTS)]
    else:
        source_tag = anticipated_tag

    return {
        "id": "",  # assigned sequentially by build_bank.py
        "subject": subject,
        "source_type": source_type,
        "source_tag": source_tag,
        "chapter": chapter,
        "question": {"en": q_en.strip(), "ta": q_ta.strip()},
        "options": options,
        "correct_option": correct_letter,
        "explanation": {"en": exp_en.strip(), "ta": exp_ta.strip()},
    }
