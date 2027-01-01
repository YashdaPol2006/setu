"""Glossary lock: every glossary term must appear in its official form.

Plain string matching, no AI. Used by the content pipeline (Colab) and by
/scan before any level is shown to a student.

Which form each level must contain:
  L1  mother-tongue term            (e.g. संवेग)
  L2  mother-tongue term AND English term (in brackets)
  L3  English term                  (code-mixed: English term, Hindi grammar)
  L4  English term                  (mother-tongue gloss is optional)
  L5  English term                  (simplified English keeps the same technical terms)
  L6  English term                  (original textbook sentence)

If a level fails, the pipeline regenerates it (max 2 retries), else falls back
to the nearest valid level (see nearest_valid_level).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .schemas import GlossaryEntry

REQUIRED: dict[int, tuple[bool, bool]] = {  # level -> (native required, english required)
    1: (True, False),
    2: (True, True),
    3: (False, True),
    4: (False, True),
    5: (False, True),
    6: (False, True),
}


@dataclass
class LockResult:
    ok: bool
    errors: list[str] = field(default_factory=list)


def _has_english(text: str, term: str) -> bool:
    pattern = r"(?<![A-Za-z])" + re.escape(term) + r"(?![A-Za-z])"
    return re.search(pattern, text, flags=re.IGNORECASE) is not None


def _has_native(text: str, form: str) -> bool:
    # substring match, so inflected forms pass: Marathi चाल -> चालीने, वेग -> वेगाने, बल -> बलाने
    return bool(form) and form in text


# Marathi case endings are written joined to the noun (चालीने, बलाला, वेगामुळे). A locked term
# followed by a separate ending ("चाल ने") is a grammar error the model makes when told to keep
# the term "exactly", so such a level fails the lock and is regenerated. Hindi writes its
# postpositions as separate words (चाल से), so this check is Marathi only.
_MR_DETACHED = r"(?:ने|ला|ना|चा|ची|चे|च्या|त|मध्ये|मुळे|वर|शी|पेक्षा|साठी|कडे|हून)"  # not ही: "संवेग ही सदिश राशी आहे" is correct


def _detached_ending(text: str, form: str, lang: str) -> bool:
    if lang != "mr" or not form:
        return False
    return re.search(re.escape(form) + r"\s+" + _MR_DETACHED + r"(?![\u0900-\u097F])", text) is not None


def check_sentence(
    levels: dict[int, str], term_ids: list[str], glossary: dict[str, GlossaryEntry], lang: str
) -> LockResult:
    res = LockResult(ok=True)
    for level, text in sorted(levels.items()):
        need_native, need_en = REQUIRED[level]
        for tid in term_ids:
            term = glossary.get(tid)
            if term is None:
                res.errors.append(f"L{level}: unknown term id '{tid}'")
                continue
            if need_native and not _has_native(text, term.native(lang)):
                res.errors.append(f"L{level}: missing official '{lang}' term for '{term.en}'")
            elif _detached_ending(text, term.native(lang), lang):
                res.errors.append(f"L{level}: case ending written apart from '{term.native(lang)}'")
            if need_en and not _has_english(text, term.en):
                res.errors.append(f"L{level}: missing English term '{term.en}'")
    res.ok = not res.errors
    return res


def nearest_valid_level(level: int, valid: set[int]) -> int | None:
    """Fallback when a level still fails after retries: the closest level that
    passed, preferring the easier one (the student can still read it)."""
    for d in range(6):
        for cand in (level - d, level + d):
            if cand in valid:
                return cand
    return None
