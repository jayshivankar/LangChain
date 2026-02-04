from langchain_core.prompts import PromptTemplate,load_prompt
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm,temperature=0.7)

parser = JsonOutputParser()

template = PromptTemplate(
    template = "Write a detailed report on {topic} in JSON format with sections: Introduction, Main Content, Conclusion \n {format_instructions}",
    input_variables = ['topic'],
    partial_variables={'format_instructions':parser.get_format_instructions()}
)

chain = template | model | parser

result = chain.invoke({'topic':'Artificial Intelligence'})
print(result)
