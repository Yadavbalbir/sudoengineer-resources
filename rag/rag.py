"""Tiny RAG: ask questions about your own PDFs and get answers with page sources.

Setup (Python 3.10+):
    pip install -r requirements.txt
    ant auth login          # or: export ANTHROPIC_API_KEY=...

Use:
    python rag.py index my_pdfs/                          # once: chunk, embed, store
    python rag.py ask "When was the Battle of Plassey?"   # every question
"""
import json
import pathlib
import sys

import anthropic
import numpy as np
from pypdf import PdfReader
from fastembed import TextEmbedding

CHUNK_WORDS = 200   # chunk size, in words
OVERLAP = 40        # words shared by neighbouring chunks, so a sentence cut at the edge isn't lost
TOP_K = 3           # how many chunks to retrieve per question
INDEX_DIR = pathlib.Path("rag_index")
EMBED_MODEL = "BAAI/bge-small-en-v1.5"   # small, free, runs on your laptop (no GPU needed)
LLM_MODEL = "claude-opus-5-5"

embedder = TextEmbedding(EMBED_MODEL)   # downloads the model (~70 MB) on first run


def normalise(vectors):
    vectors = np.array(list(vectors))
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


# ---------- Indexing (run once) ----------

def make_chunks(folder):
    """Step 1: split every PDF page into overlapping chunks, and remember where each came from."""
    chunks = []
    for pdf in sorted(pathlib.Path(folder).glob("*.pdf")):
        for page_no, page in enumerate(PdfReader(pdf).pages, start=1):
            words = (page.extract_text() or "").split()
            for start in range(0, len(words), CHUNK_WORDS - OVERLAP):
                text = " ".join(words[start:start + CHUNK_WORDS])
                chunks.append({"text": text, "source": f"{pdf.name}, p.{page_no}"})
                if start + CHUNK_WORDS >= len(words):
                    break
    return chunks


def build_index(folder):
    chunks = make_chunks(folder)
    if not chunks:
        sys.exit(f"No text found in PDFs under {folder}")
    # Step 2: embedding. Every chunk becomes a list of numbers (a vector).
    vectors = normalise(embedder.passage_embed([c["text"] for c in chunks]))
    # Step 3: vector store. Here just two files on disk; use Chroma / pgvector when it grows.
    INDEX_DIR.mkdir(exist_ok=True)
    np.save(INDEX_DIR / "vectors.npy", vectors)
    (INDEX_DIR / "chunks.json").write_text(json.dumps(chunks, ensure_ascii=False))
    print(f"Indexed {len(chunks)} chunks into {INDEX_DIR}/")


# ---------- Answering (every question) ----------

def retrieve(question):
    """Step 4: retrieval. Embed the question and pick the closest chunks."""
    vectors = np.load(INDEX_DIR / "vectors.npy")
    chunks = json.loads((INDEX_DIR / "chunks.json").read_text())
    q = normalise(embedder.query_embed(question))[0]
    scores = vectors @ q                       # cosine similarity (vectors are normalised)
    best = np.argsort(-scores)[:TOP_K]
    return [{**chunks[i], "score": float(scores[i])} for i in best]


def build_prompt(question, hits):
    """Step 5: augmentation. Put the retrieved chunks into the prompt, with their sources."""
    context = "\n\n".join(f"[{h['source']}]\n{h['text']}" for h in hits)
    return (
        "Answer the question using only the context below. "
        "After each fact, cite its source in square brackets, like [book.pdf, p.142]. "
        "If the context doesn't contain the answer, say you don't know.\n\n"
        f"<context>\n{context}\n</context>\n\nQuestion: {question}"
    )


def generate(prompt):
    """Step 6: generation. The LLM writes the answer from the prompt."""
    client = anthropic.Anthropic()
    response = client.beta.messages.create(
        model=LLM_MODEL,
        max_tokens=4096,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",          # if the model declines, the API retries on a fallback model
        messages=[{"role": "user", "content": prompt}],
    )
    if response.stop_reason == "refusal":
        return "The model declined to answer this one."
    return "".join(b.text for b in response.content if b.type == "text")


def ask(question):
    hits = retrieve(question)
    print("Retrieved:")
    for h in hits:
        print(f"  {h['score']:.2f}  {h['source']}")
    print()
    print(generate(build_prompt(question, hits)))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "index":
        build_index(sys.argv[2])
    elif len(sys.argv) == 3 and sys.argv[1] == "ask":
        ask(sys.argv[2])
    else:
        sys.exit(__doc__)
