import re
import json
import os
from sklearn.metrics.pairwise import cosine_similarity
from rag.store import embedder

SKILLS_BANK_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "skills_bank.json")

STOPWORDS = {
    "the", "a", "an", "and", "or", "for", "to", "of", "in", "on", "with", "is", "are",
    "as", "at", "by", "be", "this", "that", "will", "you", "your", "we", "our", "have",
    "has", "from", "or", "it", "its",
}


def _load_skills_bank() -> dict:
    if os.path.exists(SKILLS_BANK_PATH):
        with open(SKILLS_BANK_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def extract_keywords(text: str, skills_bank: dict | None = None) -> set:
    """Extract candidate skill/keyword tokens from text.
    Combines a known skills-bank lookup (multi-word phrases) with generic
    capitalized/technical-token heuristics as a fallback.
    """
    skills_bank = skills_bank if skills_bank is not None else _load_skills_bank()
    text_lower = text.lower()
    found = set()

    # 1. Match known skills from the bank (covers multi-word phrases like "machine learning")
    all_known_skills = set()
    for skills in skills_bank.values():
        all_known_skills.update(s.lower() for s in skills)
    for skill in all_known_skills:
        if skill in text_lower:
            found.add(skill)

    # 2. Fallback: generic word-level tokens (single words, filtered)
    tokens = re.findall(r"[a-zA-Z][a-zA-Z0-9+.#]{1,}", text_lower)
    for tok in tokens:
        if tok not in STOPWORDS and len(tok) > 2:
            found.add(tok)

    return found


def score_resume(resume_text: str, jd_text: str) -> dict:
    """Score a resume against a job description using keyword overlap + semantic similarity."""
    skills_bank = _load_skills_bank()
    resume_kw = extract_keywords(resume_text, skills_bank)
    jd_kw = extract_keywords(jd_text, skills_bank)

    matched = resume_kw & jd_kw
    missing = jd_kw - resume_kw

    r_emb = embedder.encode([resume_text])
    j_emb = embedder.encode([jd_text])
    semantic_score = float(cosine_similarity(r_emb, j_emb)[0][0])

    keyword_score = len(matched) / max(len(jd_kw), 1)
    final_score = round(0.5 * keyword_score + 0.5 * semantic_score, 3)

    return {
        "score": final_score,
        "keyword_score": round(keyword_score, 3),
        "semantic_score": round(semantic_score, 3),
        "matched_keywords": sorted(matched)[:30],
        "missing_keywords": sorted(missing)[:30],
    }
