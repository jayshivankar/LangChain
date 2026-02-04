from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

loader = TextLoader('RAG/Document_loaders/cricket.txt', encoding='utf8')
doc = loader.load()

print(doc[0])
print(doc[0].page_content)

print(doc[0].metadata)