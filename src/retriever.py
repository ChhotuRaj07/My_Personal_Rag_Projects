import json
from pathlib import Path

import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("index/vault.faiss")
records = json.loads(Path("index/records.json").read_text(encoding="utf-8"))


def retrieve(question: str, k=3):
    vector = model.encode([question], normalize_embeddings=True)
    scores, ids = index.search(vector, min(k, len(records)))
    return [records[i] for i in ids[0]]