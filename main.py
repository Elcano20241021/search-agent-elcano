from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily = TavilyClient()


@tool
def search(query: str) -> str:
    """
    tool that searches over internet
    args:
        query: The query to search for
    return:
        The search result
    """
    print(f"searching for {query}")
    return tavily.search(query=query)


llm = ChatOpenAI(model="gpt-5")  # instantiate the LLM
tools = [search]  # give a list of tools
agent = create_agent(model=llm, tools=tools)  # create the agent


def main():
    print("Hello from langchain-course!")
    result = agent.invoke(
        {
            "messages": HumanMessage(
                content="search for 3 jobs in AI engineer using langchain in portugal fully remote in linkedIn and list their details"
            )
        }
    )
    print(result)


if __name__ == "__main__":
    main()
