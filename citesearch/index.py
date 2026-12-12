"""Chunking, an inverted index, BM25 and a TF-IDF cosine baseline, from scratch.

No search library is used. The index is a dict from term to a postings list of
(chunk number, term frequency), and top-k selection uses a heap, so a query only
touches the chunks that contain at least one query term.
"""
from __future__ import annotations

import heapq
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

STOP = set("""a an and are as at be been but by can do does for from has have how i if in into is it its
of on or so than that the their them then there these they this to was were what when where which
while who why will with you your""".split())

TOKEN = re.compile(r"[a-z0-9]+")


def stem(w: str) -> str:
    """A tiny suffix stripper: 'collisions' -> 'collision', 'sorted' -> 'sort'."""
    for suf in ("ations", "ation", "ings", "ing", "ies", "ed", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            w = w[: -len(suf)] + ("y" if suf == "ies" else "")
            # "dropped" -> "dropp" -> "drop" (Porter step 1b style doubled consonant)
            if suf in ("ed", "ing", "ings") and len(w) >= 4 and w[-1] == w[-2] and w[-1] not in "lsz":
                w = w[:-1]
            break
    return w


def tokenize(text: str) -> list[str]:
    return [stem(t) for t in TOKEN.findall(text.lower()) if t not in STOP]


@dataclass
class Chunk:
    id: str          # "<file stem>#<section number>"
    title: str
    text: str


def chunk_markdown(path: Path) -> list[Chunk]:
    """One chunk per '## ' section; the document title is prefixed for context."""
    doc_title, chunks, cur, head = path.stem, [], [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            doc_title = line[2:].strip()
        elif line.startswith("## "):
            if head is not None:
                chunks.append((head, "\n".join(cur).strip()))
            head, cur = line[3:].strip(), []
        else:
            cur.append(line)
    if head is not None:
        chunks.append((head, "\n".join(cur).strip()))
    return [Chunk(f"{path.stem}#{i}", f"{doc_title} > {h}", body)
            for i, (h, body) in enumerate(chunks, 1) if body]


class Index:
    def __init__(self, chunks: list[Chunk], k1: float = 1.5, b: float = 0.75):
        self.chunks, self.k1, self.b = chunks, k1, b
        self.postings: dict[str, list[tuple[int, int]]] = defaultdict(list)
        self.lengths = []
        for i, c in enumerate(chunks):
            toks = tokenize(c.title + " " + c.text)
            self.lengths.append(len(toks))
            for term, tf in Counter(toks).items():
                self.postings[term].append((i, tf))
        self.N = len(chunks)
        self.avgdl = sum(self.lengths) / max(1, self.N)
        self._norms = None

    @classmethod
    def from_folder(cls, folder) -> "Index":
        chunks = []
        for p in sorted(Path(folder).glob("*.md")):
            chunks.extend(chunk_markdown(p))
        return cls(chunks)

    def idf(self, term: str) -> float:
        df = len(self.postings.get(term, ()))
        return math.log(1 + (self.N - df + 0.5) / (df + 0.5))

    def bm25(self, query: str, k: int = 5) -> list[tuple[float, Chunk]]:
        scores: dict[int, float] = defaultdict(float)
        for term in set(tokenize(query)):
            idf = self.idf(term)
            for i, tf in self.postings.get(term, ()):
                norm = tf + self.k1 * (1 - self.b + self.b * self.lengths[i] / self.avgdl)
                scores[i] += idf * tf * (self.k1 + 1) / norm
        return [(s, self.chunks[i]) for s, i in heapq.nlargest(k, ((s, i) for i, s in scores.items()))]

    def tfidf(self, query: str, k: int = 5) -> list[tuple[float, Chunk]]:
        """Baseline: cosine similarity of log-tf * idf vectors."""
        if self._norms is None:
            sq = defaultdict(float)
            for term, plist in self.postings.items():
                w_idf = math.log(self.N / len(plist))
                for i, tf in plist:
                    sq[i] += ((1 + math.log(tf)) * w_idf) ** 2
            self._norms = {i: math.sqrt(v) or 1.0 for i, v in sq.items()}
        q = Counter(tokenize(query))
        scores: dict[int, float] = defaultdict(float)
        for term, qtf in q.items():
            plist = self.postings.get(term)
            if not plist:
                continue
            w_idf = math.log(self.N / len(plist))
            for i, tf in plist:
                scores[i] += (1 + math.log(tf)) * w_idf * (1 + math.log(qtf)) * w_idf
        return [(s, self.chunks[i])
                for s, i in heapq.nlargest(k, ((s / self._norms[i], i) for i, s in scores.items()))]
