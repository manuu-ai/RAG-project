
from sentence_transformers import SentenceTransformer

print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "I am learning RAG",
    "Python is a programming language"
]

embeddings = model.encode(sentences)

print("Embedding shape:", embeddings.shape)
print("First embedding:", embeddings[0][:5])
print("Embedding model working successfully!")
