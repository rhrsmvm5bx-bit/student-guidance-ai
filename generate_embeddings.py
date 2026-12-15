import json
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Load existing chunks
with open("pdf_chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

# 2. Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 3. Extract text from every chunk
texts = [item["chunk"] for item in chunks]

# 4. Generate embeddings
embeddings = model.encode(
    texts,
    convert_to_numpy=True,
    show_progress_bar=True
)

# 5. Attach embeddings to their original metadata
for item, embedding in zip(chunks, embeddings):
    item["embedding"] = embedding.tolist()

# 6. Save the result
with open("embedded_chunks.json", "w", encoding="utf-8") as file:
    json.dump(chunks, file, indent=4, ensure_ascii=False)

print(f"Successfully embedded {len(chunks)} chunks.")
print(f"Embedding dimensions: {embeddings.shape[1]}")
print(f"Output saved to embedded_chunks.json")