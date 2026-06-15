from langchain_mistralai import MistralAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv



load_dotenv()
from langchain_core.documents import Document
doc =[
     Document(page_content="python is widely used in artificial intelligence ",metadata={"source":"aibook"}),
     Document(page_content="pandas is data analysis in python ",metadata={"source":" databook"}),
     Document(page_content="Neural Network are used in deep learning ",metadata={"source" :"dlbook"})
 ]


embeddings = MistralAIEmbeddings(
    model="mistral-embed",
)
vectorstore = Chroma(
    collection_name= "fhgfhjgjvbngfhgf" ,
    embedding_function=embeddings,
    persist_directory="./chroma_langchain_db",  # Where to save data locally, remove if not necessary
)
