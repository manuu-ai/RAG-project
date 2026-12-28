from rag_project.data_loader import load_all_documents
from rag_project.embeding import EmbeddingPipeline

if __name__ == "__main__":
    docs = load_all_documents("data")
    
    chunk = EmbeddingPipeline().chunk_documents(docs)
    vectorestore = EmbeddingPipeline().embed_chunks(chunk)

    print(docs)
    print(vectorestore)
