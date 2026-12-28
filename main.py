from rag_project.data_loader import load_all_documents
from rag_project.vectorstore import FaissVectorStore 

if __name__ == "__main__":
    ## this method for loading the new or update documents
    # docs = load_all_documents("data")
    # store = FaissVectorStore("faiss_store")
    # store.build_from_documents(docs)

    #############################

    # this is exiting store in faiss_store
    store = FaissVectorStore("faiss_store")
    store.load()
    print(store.query("RAg stanford", top_k=3))