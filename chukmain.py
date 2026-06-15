from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI 
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSpitter 
load_dotenv()
model =ChatMistralAI(model ="mistral-small-2506")
data =PyPDFLoader("document loaders/ragex.pdf")
doc =data.load()

spitter=RecursiveCharacterTextSpitter(
    chunk_size=100,
    chunk_overlap=30
)
chunk= splitter.split_documents(doc )
template=ChatPromptTemplate.from_messages(
    [("system","you are the AI that summarizes the text"),("human","{data}")]
)
prompt = template.format_messages(data=doc[0].page_content)

result =model.invoke(prompt)
print(result.content)
