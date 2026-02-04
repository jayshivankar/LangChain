from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

loader = PyPDFLoader('RAG/Document_loaders/dl-curriculum.pdf')
doc = loader.load()

print(doc[0].page_content)

model = ChatOpenAI()

Prompt = PromptTemplate(
    template = 'what is the document about :\n {content}',
    input_variables=['content'])

chain = Prompt | model

result = chain.invoke({'content': doc[0].page_content})
print(result.content)