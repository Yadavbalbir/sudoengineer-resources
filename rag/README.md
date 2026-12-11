# RAG: The Full Design Guide

Retrieval Augmented Generation, step by step: how an AI answers from an 800-page book in seconds, how to fix wrong chunks, how to test it, and a small working Python script for your own PDFs.

**📄 [Open the guide (PDF, 12 pages)](https://github.com/Yadavbalbir/sudoengineer-resources/blob/main/rag/RAG-Design-Guide.pdf)**

## What's inside

- RAG in one page: why not just paste the whole book
- The 6 steps with diagrams: chunks, embedding, vector DB, retrieval, augmentation, generation
- Chunk size, overlap, and where to cut
- 3 chunks wrong? How to diagnose it, then 7 fixes (hybrid search, reranking, query rewriting, metadata filters…)
- How to test a RAG system, and what changes in production
- When NOT to use RAG
- Interview answers

## Run it on your own PDFs

[`rag.py`](rag.py) is about 100 lines: a free local embedding model, NumPy as the vector store, Claude for the answer.

```bash
pip install -r requirements.txt          # Python 3.10+
ant auth login                           # or: export ANTHROPIC_API_KEY=...
python rag.py index my_pdfs/             # once
python rag.py ask "When was the Battle of Plassey?"
```

The first run downloads the embedding model (about 70 MB). Each question is one Claude API call, billed per token by Anthropic.

---
More free guides: [all resources](../README.md) · Instagram [@sudoengineer.ai](https://www.instagram.com/sudoengineer.ai/)
