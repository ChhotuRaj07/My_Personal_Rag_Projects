import json
from pathlib import Path

import faiss
from sentence_transformers import SentenceTransformer

from chunker import chunk
from collector import collect

records = []
docs = collect("vault")
for path, text in docs:
    for piece in chunk(text):
        records.append({"source": path, "text": piece})

print("Documents :", len(docs))
print("Chunks :", len(records))
if not records:
    raise SystemExit("No text found. Put a .txt, .md, .html or .pdf file in vault/")

model = SentenceTransformer("all-MiniLM-L6-v2")
vectors = model.encode([r["text"] for r in records], normalize_embeddings=True)

index = faiss.IndexFlatIP(vectors.shape[1])
index.add(vectors)

Path("index").mkdir(exist_ok=True)
faiss.write_index(index, "index/vault.faiss")
Path("index/records.json").write_text(json.dumps(records), encoding="utf-8")
print("Saved the index to index/")