from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(model='gpt-4o', temperature=0.7)

template = PromptTemplate(
    template = "Give a detailed explanation of the following concept: {concept}",
    input_variables=['concept']
)

parser = StrOutputParser()

chain = template | model | parser
print(chain.invoke({'concept': 'Agentic AI'}))