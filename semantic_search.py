import json
import numpy as np
from sentence_transformers import SentenceTransformer

# Load embedded chunks
with open("embedded_chunks.json", "r") as file:
    chunks = json.load(file)

# Get student question
question = input("Enter your question: ")

print("Student question:", question)

# Load the same embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Convert student question into an embedding
question_embedding = model.encode(question)
magnitude_question = np.linalg.norm(question_embedding)

results = []

for chunk in chunks:
    chunk_embedding = np.array(chunk["embedding"])
    dot_product = np.dot(question_embedding, chunk_embedding)
    magnitude_chunk = np.linalg.norm(chunk_embedding)
    similarity = dot_product / (magnitude_question * magnitude_chunk)
    results.append({
        "chunk_id": chunk["chunk_id"],
        "page": chunk["page"],
        "similarity": similarity,
        "chunk": chunk["chunk"]
    })

sorted_results = sorted(results, key=lambda item: item["similarity"], reverse=True)
top_3 = sorted_results[:3]

print("\n===== TOP 3 RELEVANT CHUNKS =====")

for rank, result in enumerate(top_3, start=1):
    print(f"\nRank: {rank}")
    print(f"Chunk ID: {result['chunk_id']}")
    print(f"Page: {result['page']}")
    print(f"Similarity: {result['similarity']:.4f}")
    print(f"Content:\n{result['chunk']}")
    print("-" * 60)