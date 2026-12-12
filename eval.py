"""Evaluate retrieval (BM25 vs TF-IDF) and, optionally, cited answers from a local LLM.

    python3 eval.py                         # retrieval only, no LLM needed
    python3 eval.py --answers --model llama3.1:8b
"""
import argparse
import json
from pathlib import Path

from citesearch import Index
from citesearch.answer import answer

HERE = Path(__file__).parent


def load():
    return [json.loads(l) for l in (HERE / "questions.jsonl").read_text().splitlines() if l.strip()]


def retrieval(idx, qs):
    out = {}
    for name, fn in (("bm25", idx.bm25), ("tfidf", idx.tfidf)):
        r1 = r3 = rr = 0.0
        ans = [q for q in qs if q["gold"]]
        misses = []
        for q in ans:
            ids = [c.id for _, c in fn(q["question"], k=10)]
            rank = ids.index(q["gold"]) + 1 if q["gold"] in ids else None
            r1 += rank == 1; r3 += bool(rank and rank <= 3); rr += 1 / rank if rank else 0
            if rank != 1:
                misses.append((q["id"], rank))
        n = len(ans)
        out[name] = {"recall@1": round(r1 / n, 3), "recall@3": round(r3 / n, 3), "MRR": round(rr / n, 3),
                     "not_rank_1": misses}
    return out


def answers(idx, qs, model):
    rows = []
    for q in qs:
        a = answer(idx, q["question"], model=model)
        row = {"id": q["id"], "answerable": bool(q["gold"]), "abstained": a.abstained, "text": a.text,
               "sources": a.sources, "gold_retrieved": bool(q["gold"] and q["gold"] in a.sources)}
        row.update({k: v for k, v in a.checks.items()})
        rows.append(row)
        print(f"{q['id']} {'ABSTAIN' if a.abstained else 'answer '} {a.checks.get('valid', '-')}/"
              f"{a.checks.get('sentences', '-')} cited  {a.text[:80]!r}", flush=True)
    ansd = [r for r in rows if r["answerable"]]
    unans = [r for r in rows if not r["answerable"]]
    answered = [r for r in ansd if not r["abstained"]]
    sents = sum(r.get("sentences", 0) for r in answered)
    summary = {
        "model": model,
        "answerable_answered": f"{len(answered)}/{len(ansd)}",
        "unanswerable_abstained": f"{sum(r['abstained'] for r in unans)}/{len(unans)}",
        "sentences_validly_cited": f"{sum(r.get('valid', 0) for r in answered)}/{sents}",
        "sentences_grounded": f"{sum(r.get('grounded', 0) for r in answered)}/{sents}",
    }
    return summary, rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--answers", action="store_true")
    ap.add_argument("--model", default="llama3.1:8b")
    a = ap.parse_args()
    idx = Index.from_folder(HERE / "corpus")
    qs = load()
    print(f"{len(idx.chunks)} chunks, {len(idx.postings)} terms, {len(qs)} questions")
    res = {"retrieval": retrieval(idx, qs)}
    print(json.dumps(res["retrieval"], indent=1))
    if a.answers:
        summary, rows = answers(idx, qs, a.model)
        print(json.dumps(summary, indent=1))
        res["answers"] = {"summary": summary, "rows": rows}
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / ("eval_" + a.model.replace(":", "_") + ".json" if a.answers else "eval_retrieval.json")).write_text(json.dumps(res, indent=1))
