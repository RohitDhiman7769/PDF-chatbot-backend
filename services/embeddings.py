from sentence_transformers import SentenceTransformer
import numpy as np

_MODEL = SentenceTransformer("all-MiniLM-L6-v2")

def create_embeddings(chunks):
    embeddings = _MODEL.encode(chunks)
    return np.array(embeddings)