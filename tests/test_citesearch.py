import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from citesearch import Index, tokenize  # noqa: E402
from citesearch.answer import check_citations  # noqa: E402
from citesearch.index import Chunk, stem  # noqa: E402


class TokenTests(unittest.TestCase):
    def test_stemming(self):
        self.assertEqual(stem("collisions"), "collision")
        self.assertEqual(stem("dropped"), "drop")
        self.assertEqual(stem("queries"), "query")
        self.assertEqual(stem("sorting"), "sort")

    def test_stopwords_removed(self):
        self.assertEqual(tokenize("What is the heap"), ["heap"])


class IndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.idx = Index.from_folder(ROOT / "corpus")

    def test_chunk_ids(self):
        self.assertIn("heaps#2", [c.id for c in self.idx.chunks])

    def test_bm25_top_hit(self):
        self.assertEqual(self.idx.bm25("max-heap with heapq", k=1)[0][1].id, "heaps#4")

    def test_unknown_terms_return_nothing(self):
        self.assertEqual(self.idx.bm25("trie", k=3), [])

    def test_scores_sorted(self):
        scores = [s for s, _ in self.idx.bm25("hash collision bucket", k=5)]
        self.assertEqual(scores, sorted(scores, reverse=True))


class CitationTests(unittest.TestCase):
    chunks = [Chunk("a#1", "Heaps", "A binary heap stores the minimum at index zero."),
              Chunk("b#1", "Stacks", "A stack is last in first out.")]

    def test_valid_grounded(self):
        r = check_citations("The minimum of a binary heap is at index zero [1]. A stack is last in first out [2].", self.chunks)
        self.assertEqual((r["sentences"], r["valid"], r["grounded"]), (2, 2, 2))

    def test_bad_number_and_missing_cite(self):
        r = check_citations("Heaps are great [7]. Queues are fair.", self.chunks)
        self.assertEqual((r["sentences"], r["cited"], r["valid"]), (2, 1, 0))

    def test_ungrounded_claim(self):
        r = check_citations("Fibonacci heaps give constant amortized decrease-key [1].", self.chunks)
        self.assertEqual(r["grounded"], 0)


if __name__ == "__main__":
    unittest.main()
