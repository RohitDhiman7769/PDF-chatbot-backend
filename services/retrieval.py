from typing import List
from sentence_transformers import SentenceTransformer

from vector_db import db as vector_db

# Load a lightweight sentence-transformers model once
_MODEL = SentenceTransformer("all-MiniLM-L6-v2")


def create_query_embedding(question: str) -> List[float]:
    """Return an embedding vector for the input question.

    Uses sentence-transformers. Returns a Python list of floats.
    """
    emb = _MODEL.encode(question)
    # Convert numpy array to list if necessary
    try:
        return emb.tolist()
    except Exception:
        return list(map(float, emb))


def search_similar_chunks(query_embedding: List[float], top_k: int = 5) -> List[str]:
    """Query the vector DB for the most similar chunks and return their texts.

    This expects `vector_db.db.index` (or similar) to expose a `query` method that
    accepts `vector=` and `top_k=` and returns matches with metadata containing `text`.
    Returns an empty list on error.
    """
    try:
        index = vector_db.index
        # Pinecone/other index clients return different shapes; handle common cases
        res = index.query(vector=query_embedding, top_k=top_k, include_metadata=True)

        # Try to extract matches in a few possible response shapes
        matches = []
        if isinstance(res, dict):
            matches = res.get("matches") or res.get("results", [])[0].get("matches", []) if res.get("results") else []
        else:
            # Some clients return an object with .matches
            matches = getattr(res, "matches", [])

        texts = []
        for m in matches:
            if isinstance(m, dict):
                metadata = m.get("metadata") or {}
            else:
                metadata = getattr(m, "metadata", {}) or {}

            text = metadata.get("text")
            if text:
                texts.append(text)

        return texts
    except Exception:
        return []
