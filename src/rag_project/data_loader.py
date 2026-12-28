from langchain_community.docstore import document
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders import JSONLoader
from langchain_community.document_loaders.excel import UnstructuredExcelLoader
from langchain_community.document_loaders import PyMuPDFLoader, PyPDFLoader
# from langchain_community
from pathlib import Path

def load_all_documents(data_dir):
    all_document = []
    data_path = Path(data_dir).resolve()
    print(f"Data Path: {data_path}")

    pdf_files = list(data_path.glob("**/*.pdf"))

    for pdf_file in pdf_files:
        try:
            loader = PyMuPDFLoader(pdf_file)
            lod = loader.load()
            print(f"loaded the pdf {lod}")
            all_document.extend(lod)

        except Exception as e:
            print(f"error {e}")
    
        docx_files = list(data_path.glob("**/*.docx"))

    for docx_file in docx_files:
        try:
            loader = Docx2txtLoader(docx_file)
            lod = loader.load()
            print(f"loaded the docx {lod}")
            all_document.extend(lod)

        except Exception as e:
            print(f"error {e}")
    
    
    json_files = list(data_path.glob("**/*.json"))

    for json_file in json_files:
        try:
            loader = JSONLoader(json_file)
            lod = loader.load()
            print(f"loaded the JSON {lod}")
            all_document.extend(lod)

        except Exception as e:
            print(f"error {e}")

    return all_document

if __name__ == "__main__":
    docs = load_all_documents("data")
    print(f"Loaded {len(docs)} documents.")
    print("Example document:", docs[0] if docs else None)





