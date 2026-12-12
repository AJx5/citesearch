# citesearch

**Search your own notes and get answers that cite their sources, then check those citations.**

Most "chat with your notes" demos call a vector-database library and stop at a nice-looking
answer. citesearch is built from scratch with the standard library only, and it ships with the
part that usually gets skipped: **measurements**.

- **Retrieval:** a markdown section chunker, tokenizer, stopwords, a small stemmer, an
  **inverted index** (term → postings list) and **BM25** ranking with heap-based top-k. A query
  only touches chunks that share a term with it. A TF-IDF cosine ranker is included as a baseline.
- **Answering:** the top 3 sections go to a *local* LLM (Ollama) with numbered sources. The model
  must cite every sentence, or reply exactly "I don't know based on these notes." If no section
  shares a term with the question, it abstains without calling the model.
- **Checking:** every sentence of the answer is tested for a citation, for a source number
  that exists, and for **grounding**: at least 60% of the sentence's content words must appear in
  the section it cites. Unsupported sentences are listed.

```bash
python3 -m citesearch "why can't a list be a dictionary key"
python3 -m citesearch "how does heap sort work" --search-only
python3 eval.py                                   # retrieval metrics, no LLM needed
python3 eval.py --answers --model llama3.1:8b     # adds answer + citation metrics
python3 -m unittest discover -s tests
```

## Evaluation

The demo corpus is 8 original notes on data structures (32 sections, about 2,000 words) written for
this project. `questions.jsonl` has **24 paraphrased questions**, each with one gold section, and **6
questions the notes cannot answer** (tries, B+ trees, skip lists, ...).

**Retrieval (24 answerable questions):**

| Ranker | Recall@1 | Recall@3 | MRR |
|---|---|---|---|
| **BM25** | **0.833** | **0.958** | **0.906** |
| TF-IDF cosine | 0.792 | 0.958 | 0.878 |

An earlier run had R@3 0.917. The miss was a stemmer bug ("dropped" became "dropp"), fixed with a
general doubled-consonant rule. Both runs are kept in `results/`.

**Answers (llama3.1:8b, local, temperature 0):**

| Metric | Result |
|---|---|
| Answerable questions answered | 23/24 (the one refusal was a retrieval miss: the gold section ranked 4th) |
| Unanswerable questions refused | **6/6** (no hallucinated answers about tries, B+ trees, skip lists...) |
| Sentences with a valid citation | 40/45 |
| Sentences passing the grounding check | 32/45 |

I hand-checked the 8 sentences that had a citation but failed grounding. **6 are real problems the checker caught**: a self-contradiction ("it is not possible for any sorting algorithm to beat n log n" right after correctly naming counting sort), an unrelated graph fact pulled into a merge sort answer, a citation to the wrong section, and explanations that aren't in the notes. **2 are false alarms** on close paraphrases. A word-overlap check is crude but cheap, and here it caught most of the real problems.

## Credit and context

BM25 is the classic Robertson–Spärck Jones ranking function, implemented here from its textbook
formula. The project's focus on evaluation and grounded citations follows recurring 2026 advice for
AI-engineering portfolios: recruiters see many plain chatbots, and evaluation and guardrails are what
stand out (for example Scaler's "10 AI Portfolio Projects" and Towards Data Science's "The machine
learning projects employers want to see"). All corpus text, questions and code are original.

### People and resources

- **Stephen Robertson and Karen Spärck Jones**: the probabilistic relevance model behind BM25 (see Robertson & Zaragoza, "The Probabilistic Relevance Framework: BM25 and Beyond", 2009).
- **Martin Porter**: the suffix-stripping stemmer, whose approach the simpler stemmer here follows.
- **Scaler** and **Towards Data Science** authors: the portfolio advice cited above.
- **Models and runtime:** local models served with [Ollama](https://ollama.com): Meta's Llama 3.1 8B ("Built with Llama", used under the Llama 3.1 Community License).
- **Development:** built with [Claude Code](https://claude.com/claude-code) (Anthropic) as an AI pair programmer.

## License

MIT. See [LICENSE](LICENSE).
