from rag.coach import get_client, DEFAULT_MODEL


def generate_feedback(score_result: dict, resume_text: str, jd_text: str) -> str:
    """Generate human-readable feedback on resume gaps using the same HF client as the coach."""
    prompt = f"""You are an expert resume reviewer. Given this resume and job description,
explain the key gaps and suggest specific rewording or additions. Be concise and actionable
(bullet points where useful).

Missing keywords/skills: {', '.join(score_result['missing_keywords']) or 'none detected'}
Match score: {score_result['score']}

Resume excerpt:
{resume_text[:1500]}

Job description excerpt:
{jd_text[:1000]}"""

    client = get_client()
    completion = client.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
        max_tokens=400,
    )
    return completion.choices[0].message.content
