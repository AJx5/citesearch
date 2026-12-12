"""Answer a question from retrieved chunks, then check every citation."""
from __future__ import annotations

import json
import re
import urllib.request
from dataclasses import dataclass, field

from .index import Index, tokenize

IDK = "I don't know based on these notes."

PROMPT = """Answer the question using ONLY the numbered sources below.
- Put a citation like [1] or [2] at the end of every sentence, naming the source it came from.
- Keep the answer to at most 3 sentences.
- If the sources do not contain the answer, reply with exactly: {idk}

Sources:
{sources}

Question: {question}
Answer:"""


@dataclass
class Answer:
    question: str
    text: str
    sources: list = field(default_factory=list)       # chunk ids, in citation order [1], [2], ...
    abstained: bool = False
    reason: str = ""
    checks: dict = field(default_factory=dict)


def _ollama(prompt, model, host="http://localhost:11434", timeout=300):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False,
                       "options": {"temperature": 0, "seed": 7}}).encode()
    req = urllib.request.Request(host + "/api/generate", data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        text = json.loads(r.read())["response"]
    return re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()


SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z])")
CITE = re.compile(r"\[(\d+)\]")


def check_citations(text: str, chunks) -> dict:
    """Every sentence needs a valid citation, and its words should appear in what it cites."""
    sents = [s.strip() for s in SENT.split(text) if s.strip()]
    if not sents:
        return {"sentences": 0, "cited": 0, "valid": 0, "grounded": 0}
    cited = valid = grounded = 0
    unsupported = []
    for s in sents:
        nums = [int(n) for n in CITE.findall(s)]
        if nums:
            cited += 1
        ok = [n for n in nums if 1 <= n <= len(chunks)]
        if nums and len(ok) == len(nums):
            valid += 1
            words = set(tokenize(CITE.sub("", s)))
            src = set()
            for n in ok:
                src |= set(tokenize(chunks[n - 1].title + " " + chunks[n - 1].text))
            if words and len(words & src) / len(words) >= 0.6:
                grounded += 1
            else:
                unsupported.append(s)
    return {"sentences": len(sents), "cited": cited, "valid": valid, "grounded": grounded,
            "unsupported": unsupported}


def answer(index: Index, question: str, model: str = "llama3.1:8b", k: int = 3,
           min_score: float = 0.0) -> Answer:
    hits = index.bm25(question, k=k)
    if not hits or hits[0][0] < min_score:
        return Answer(question, IDK, abstained=True,
                      reason=f"retrieval too weak (best score {hits[0][0] if hits else 0:.2f} < {min_score})")
    chunks = [c for _, c in hits]
    sources = "\n\n".join(f"[{i}] ({c.title}) {c.text}" for i, c in enumerate(chunks, 1))
    text = _ollama(PROMPT.format(idk=IDK, sources=sources, question=question), model)
    a = Answer(question, text, sources=[c.id for c in chunks])
    if "don't know" in text.lower() or "do not know" in text.lower():
        a.abstained, a.reason = True, "model said the sources do not contain the answer"
        return a
    a.checks = check_citations(text, chunks)
    return a
