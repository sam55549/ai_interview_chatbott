"""RAG interview coach: retrieves relevant corpus chunks, then generates a coaching
response via Hugging Face Inference Providers (cloud, no local model load)."""
import os
from openai import OpenAI
from rag.retriever import retrieve

DEFAULT_MODEL = os.environ.get("HF_MODEL", "meta-llama/Llama-3.1-8B-Instruct")

_client = None


def get_client() -> OpenAI:
    global _client
    if _client is None:
        token = os.environ.get("HF_TOKEN")
        if not token:
            raise RuntimeError(
                "HF_TOKEN is not set. Create one at huggingface.co/settings/tokens "
                "(with 'Make calls to Inference Providers' permission) and set it as an env var."
            )
        _client = OpenAI(base_url="https://router.huggingface.co/v1", api_key=token)
    return _client


def coach_response(
    query: str,
    history: list[dict],
    temperature: float = 0.7,
    max_tokens: int = 300,
    model: str = DEFAULT_MODEL,
) -> str:
    """
    history: list of {"role": "user"|"assistant", "content": str}, prior turns only
             (does not include the current query).
    """
    context_chunks = retrieve(query, k=4)
    context = "\n\n".join(context_chunks) if context_chunks else "No specific reference material found."

    system_prompt = (
        "You are a supportive, knowledgeable interview coach. Use the reference context "
        "below where relevant, but rely on your own expertise too. Give specific, actionable "
        "feedback. Ask a follow-up question when it helps the learner practice further.\n\n"
        f"Reference context:\n{context}"
    )

    messages = [{"role": "system", "content": system_prompt}] + history + [
        {"role": "user", "content": query}
    ]

    client = get_client()
    completion = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return completion.choices[0].message.content
