from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter

splt=CharacterTextSplitter(
    separator="",
    chunk_size =10,
    chunk_overlap=1
)
data =TextLoader("document loaders/noteschar.txt")
doc =data.load()
chu=splt.split_documents(doc)
for i in chu:
    print(i.page_content)
    print()