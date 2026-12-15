
from sentence_transformers import SentenceTransformer

# Load our downloaded model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Sample sentence
text = "Big data is characterized by volume, velocity and variety."

# Convert text into an embedding
embedding = model.encode(text)

# Display results
print("Embedding:", embedding)
print("Embedding dimensions:", len(embedding))
print("Data type:", embedding.dtype)
