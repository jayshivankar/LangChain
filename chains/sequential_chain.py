from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(model='gpt-4o', temperature=0.7)

Prompt_1 = PromptTemplate(
    template = "Give 2 names of the players who play the particular sport: {sport}",
    input_variables=['sport']
)

Prompt_2 = PromptTemplate(
    template = "For the following names {names},tell their country of origin.",
    input_variables=['names']
)

parser = StrOutputParser()

chain = Prompt_1 | model | parser | Prompt_2 | model | parser
print(chain.invoke({'sport': 'Cricket'}))