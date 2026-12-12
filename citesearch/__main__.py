"""python -m citesearch "your question" [--folder corpus] [--search-only] [--model llama3.1:8b]"""
import argparse
from pathlib import Path

from .answer import answer
from .index import Index


def main():
    ap = argparse.ArgumentParser(prog="citesearch")
    ap.add_argument("question")
    ap.add_argument("--folder", default=str(Path(__file__).parent.parent / "corpus"))
    ap.add_argument("--search-only", action="store_true")
    ap.add_argument("--model", default="llama3.1:8b")
    ap.add_argument("-k", type=int, default=3)
    a = ap.parse_args()
    idx = Index.from_folder(a.folder)
    for s, c in idx.bm25(a.question, k=a.k):
        print(f"{s:6.2f}  {c.id:24s} {c.title}")
    if a.search_only:
        return
    ans = answer(idx, a.question, model=a.model, k=a.k)
    print("\n" + ans.text)
    if ans.abstained:
        print(f"\n(abstained: {ans.reason})")
    else:
        print("\nsources: " + ", ".join(f"[{i}] {s}" for i, s in enumerate(ans.sources, 1)))
        ch = ans.checks
        print(f"citation check: {ch['valid']}/{ch['sentences']} sentences validly cited, "
              f"{ch['grounded']}/{ch['sentences']} grounded in their source")


if __name__ == "__main__":
    main()
