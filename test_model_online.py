from sentence_transformers import SentenceTransformer
import time

print("Starting model loading test...")

start = time.time()

try:
    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2",
        local_files_only=False
    )

    print("Model loaded successfully!")
    print("Loading time:", round(time.time() - start, 2), "seconds")

    embeddings = model.encode([
        "I am learning RAG",
        "Python is a programming language"
    ])

    print("Embedding shape:", embeddings.shape)

except Exception as e:
    print("ERROR:", repr(e))
