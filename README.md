### Python

#run 
cd ~/Python/RAG-Project

source .venv/bin/activate

uv pip install -r requirement.txt

python function:

* open() [read(), write(), so...]
* TextLoader()


// data folder (contains the data in form of .txt or .pdf files) 


// use different type document loader in [langchain document loader]

// chunking separator ["\n\n", "\n", " ", ""]

// Embedding (text -> vector)--> open source
    sentance-transforms is opensource from huggingface
    chromdb -> to vector in database 