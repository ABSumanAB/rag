from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


data=PyPDFLoader("document loaders/ragex.pdf")
docs=data.load()
text_splitter = RecursiveCharacterTextSplitter(
    # Set a really small chunk size, just to show.
    chunk_size=100,
    chunk_overlap=10,
    
)
chunks=text_splitter.split_documents(docs)
print(chunks[0].page_content)