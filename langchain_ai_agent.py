import requests
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_react_agent, AgentExecutor
from langsmith import Client

load_dotenv()


# -------------------- TOOLS --------------------

@tool
def fetch_streaming_availability(movie: str, year: int) -> dict:
    """
    Fetch movie details from the OMDB API.
    """
    url = (
        f"http://www.omdbapi.com/"
        f"?apikey=f5dd2737&t={movie}&y={year}&plot=full"
    )
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


search_tool = DuckDuckGoSearchRun()


# -------------------- LLM --------------------

llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0
)


# -------------------- PROMPT --------------------

client = Client()
react_prompt = client.pull_prompt("hwchase17/react")


# -------------------- AGENT --------------------

agent = create_react_agent(
    llm=llm,
    tools=[fetch_streaming_availability, search_tool],
    prompt=react_prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=[fetch_streaming_availability, search_tool],
    verbose=True
)


# -------------------- RUN --------------------

result = agent_executor.invoke(
    {
        "input": (
            "Give me a detailed summary of the movie Tenet released in 2020 "
            "and also tell me more about the actors in the movie."
        )
    }
)

print(result["output"])

