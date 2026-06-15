from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import TokenTextSplitter

data=PyPDFLoader("document loaders/ragex.pdf")
docs=data.load()
splitter=TokenTextSplitter(
    chunk_size=100,
    chunk_overlap=10,

)
chunk=splitter.split_documents(docs)
print(chunk[0].page_content)